#!/usr/bin/env python3
"""Build BRC-222 bridges. Standard library only.

  bridge.py resolve RELATIONSHIP
      Print the canonical name and whether the ends must be swapped.
  bridge.py anchor --url URL --exact "QUOTE" [--fetch] [--prefix P] [--suffix S] [--date YYYY-MM-DD] [--title T]
      Print an anchor. With --fetch, the page is downloaded, the quote is checked to be on it,
      and prefix, suffix, title and date are filled in where they can be found.
      With --archive, it also asks the Wayback Machine for a timestamped snapshot (the anchor proof).
  bridge.py build --from A.json --to B.json --relationship NAME --argument ARG.json [--explanation TEXT]
      Print {"brc222": <OrdinalBridge JSON-LD>, "canopi": <POST /v1/bridges body>} in canonical form.
      ARG.json is the relationship argument: {"subject": ..., <the fields for the relationship in
      the relationship's proofTemplate in the vocabulary>}. It becomes the bridge's "proof" object.
  bridge.py template RELATIONSHIP
      Print the argument fields to fill in for a relationship.

The vocabulary is read from ../references/vocabulary.json. https://brc222.org/vocabulary.json is the source of truth;
refresh the copy with `bridge.py vocab --update`.
"""

from __future__ import annotations

import argparse
import datetime
import hashlib
import html
import json
import re
import sys
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

VOCAB_PATH = Path(__file__).resolve().parent.parent / "references" / "vocabulary.json"
VOCAB_URL = "https://brc222.org/vocabulary.json"
UA = "brc222-bridge-skill/0.1"  # brc222.org refuses Python's default user agent
CONTEXT_CHARS = 32
RETIRED = {"direction", "related", "relatesto", "timeline", "amplifies", "contextualizes", "iscontradictedby",
           "contradictedby"}


def die(msg: str) -> None:
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


# ---------- vocabulary ----------

def norm_key(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())


def load_vocab() -> dict:
    return json.loads(VOCAB_PATH.read_text(encoding="utf-8"))


def lookup_table(vocab: dict) -> dict:
    table = {}
    for r in vocab["relationships"]:
        for n in [r["name"], *r.get("aliases", [])]:
            table[norm_key(n)] = (r["name"], False, r)
        if not r.get("symmetric"):
            for n in [r["inverse"], *r.get("inverseAliases", [])]:
                table[norm_key(n)] = (r["name"], True, r)
    return table


def resolve(raw: str) -> tuple[str, bool, dict]:
    vocab = load_vocab()
    hit = lookup_table(vocab).get(norm_key(raw))
    if not hit:
        names = [r["name"] for r in vocab["relationships"]] + [r["inverse"] for r in vocab["relationships"] if not r.get("symmetric")]
        why = " It was retired from BRC-222." if norm_key(raw) in RETIRED else ""
        die(f"'{raw}' is not a BRC-222 relationship.{why} Allowed: {', '.join(names)}")
    return hit


# ---------- anchors (Canopi ContextAnchor shape, so Canopi and the registry hash them the same way) ----------

def normalize_url(url: str) -> str:
    """Canopi's canonicalPublisherPageUrlForHash, as ported in Bridgit-DAO/bridge-agent (anchors.normalize_url)."""
    try:
        u = urllib.parse.urlsplit(url.strip())
        if not u.scheme or not u.hostname:
            raise ValueError
        host = u.hostname.lower()
        bare = re.sub(r"^www\.", "", host)
        if bare.endswith("metawebbook.com"):
            frag = re.sub(r"^#?/?", "", u.fragment).strip()
            m = re.match(r"^(?:viewer/)?(ch\d+|intro|epilogue)/?$", frag, re.I)
            if re.search(r"viewer\.htm", u.path, re.I) and m:
                return f"https://{bare}/viewer/{m.group(1).lower()}"
        port = u.port
        default = {"http": 80, "https": 443}.get(u.scheme.lower())
        origin = f"{u.scheme.lower()}://{host}" + (f":{port}" if port and port != default else "")
        path = u.path or "/"
        if len(path) > 1 and path.endswith("/"):
            path = path[:-1]
        out = (origin + path + (f"?{u.query}" if u.query else "")).lower()
        return out[:-1] if out.endswith("/") else out
    except ValueError:
        return url.lower()


def ws(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def identity_hash(url: str, exact: str, instance: int) -> str:
    key = f"{normalize_url(url)}\0{ws(exact.lower())}\0{instance}"
    return hashlib.sha256(key.encode("utf-8")).hexdigest()


class _Text(HTMLParser):
    SKIP = {"script", "style", "noscript", "template", "svg"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts, self.depth, self.meta, self.title, self._in_title = [], 0, {}, "", False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in self.SKIP:
            self.depth += 1
        elif tag == "title":
            self._in_title = True
        elif tag == "meta":
            k = (a.get("property") or a.get("name") or a.get("itemprop") or "").lower()
            if k and a.get("content"):
                self.meta.setdefault(k, a["content"])
        elif tag in {"p", "div", "br", "li", "h1", "h2", "h3", "h4", "tr", "section", "article"}:
            self.parts.append(" ")

    def handle_endtag(self, tag):
        if tag in self.SKIP and self.depth:
            self.depth -= 1
        elif tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        elif not self.depth:
            self.parts.append(data)


def now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def sha256(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def archive(url: str) -> str | None:
    """Ask the Wayback Machine to snapshot the page; return the snapshot URL, or None if it refused."""
    try:
        req = urllib.request.Request("https://web.archive.org/save/" + url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=120) as r:
            loc = r.headers.get("Content-Location") or ""
            final = r.geturl()
        if loc.startswith("/web/"):
            return "https://web.archive.org" + loc
        return final if "/web/" in final else None
    except Exception as e:  # network refusals are common; the bridge is still valid without a snapshot
        print(f"note: no snapshot ({e}); add one by hand with --snapshot if you can.", file=sys.stderr)
        return None


def fetch_page(url: str) -> tuple[str, dict]:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,text/plain;q=0.9"})
    with urllib.request.urlopen(req, timeout=30) as r:
        body = r.read(5_000_000)
        raw = body.decode(r.headers.get_content_charset() or "utf-8", errors="replace")
    capture = {"pageSha256": sha256(body), "retrievedAt": now()}
    if "<" not in raw[:2000]:
        return ws(raw), {"capture": capture}
    p = _Text()
    p.feed(raw)
    m = p.meta
    info = {
        "title": ws(m.get("og:title") or p.title) or None,
        "author": m.get("author") or m.get("article:author") or None,
        "datePublished": (m.get("article:published_time") or m.get("datepublished") or m.get("date") or "")[:10] or None,
        "capture": capture,
    }
    return ws(html.unescape("".join(p.parts))), info


def make_anchor(a) -> dict:
    exact = ws(a.exact)
    prefix, suffix, meta = a.prefix, a.suffix, {}
    instance = a.instance
    if a.fetch:
        text, meta = fetch_page(a.url)
        hits = [m.start() for m in re.finditer(re.escape(exact), text)]
        if not hits:
            die("the exact quote was not found on the page. Copy it again, verbatim, from the page as it is now.")
        if len(hits) > 1 and instance == 0 and not prefix:
            print(f"note: the quote occurs {len(hits)} times; using the first. Pass --instance N to pick another.",
                  file=sys.stderr)
        if instance >= len(hits):
            die(f"--instance {instance} but the quote occurs only {len(hits)} time(s)")
        at = hits[instance]
        prefix = prefix or text[max(0, at - CONTEXT_CHARS):at]
        suffix = suffix or text[at + len(exact):at + len(exact) + CONTEXT_CHARS]
    selector = {"type": "TextQuoteSelector", "exact": exact}
    if prefix:
        selector["prefix"] = prefix
    if suffix:
        selector["suffix"] = suffix
    anchor = {"schemaVersion": 1, "anchorType": "text", "pageUrl": a.url, "textQuote": selector,
              "anchorIdentityHash": identity_hash(a.url, exact, instance)}
    if instance:
        anchor["instanceIndex"] = instance
    for k in ("title", "author", "datePublished"):
        v = getattr(a, {"datePublished": "date"}.get(k, k), None) or meta.get(k)
        if v:
            anchor[k] = v
    # Anchor proof (BRC-222 2.2.0): what the bridger saw, and when. Not part of the anchor's identity.
    capture = {"exactSha256": sha256(exact.encode("utf-8")), **meta.get("capture", {})}
    snap = a.snapshot or (archive(a.url) if a.archive else None)
    if snap:
        capture["snapshot"] = snap
    anchor["capture"] = capture
    return anchor


# ---------- bridge ----------

def to_brc222_end(anchor: dict) -> dict:
    q = anchor["textQuote"]
    end = {"@type": "WebPage", "@id": anchor["pageUrl"],
           "content": {"@type": "TextQuoteSelector", **{k: q[k] for k in ("exact", "prefix", "suffix") if k in q}}}
    md = {k: anchor[k] for k in ("title", "author", "datePublished") if anchor.get(k)}
    if md:
        end["metadata"] = md
    return end


def load_templates() -> dict:
    """Proof templates, from the vocabulary (BRC-222 2.2.0+): {"common": {...}, "templates": {name: proofTemplate}}."""
    v = load_vocab()
    if "proofCommonFields" not in v:
        die("this vocabulary predates proof templates (2.2.0). Run `bridge.py vocab --update`.")
    return {"common": v["proofCommonFields"], "templates": {r["name"]: r["proofTemplate"] for r in v["relationships"]}}


def check_argument(name: str, arg: dict) -> dict:
    t = load_templates()
    fields = {**t["common"], **t["templates"][name]["fields"]}
    missing = [f for f in fields if not ws(str(arg.get(f, "")))]
    if missing:
        die(f"the argument for '{name}' is missing: {', '.join(missing)}. Run `bridge.py template {name}`.")
    extra = [f for f in arg if f not in fields]
    if extra:
        die(f"fields not in the '{name}' template: {', '.join(extra)}. Did you pick the right relationship?")
    if name == "isConfirmedBy" and arg["decisiveBy"] not in ("primaryRecord", "replication", "decisiveCheck"):
        die("decisiveBy must be primaryRecord, replication or decisiveCheck")
    return {"@type": "RelationshipArgument", "relationship": name, **{f: ws(str(arg[f])) for f in fields}}


def field_label(field: str) -> str:
    return re.sub(r"([A-Z])", lambda m: " " + m.group(1).lower(), field).capitalize()


def end_proof(anchor: dict) -> dict:
    c = anchor.get("capture") or {}
    out = {k: c[k] for k in ("exactSha256", "pageSha256", "retrievedAt", "snapshot") if c.get(k)}
    if anchor.get("datePublished"):
        out["datePublished"] = anchor["datePublished"]
    return out


def build(a) -> dict:
    src = json.loads(Path(a.from_).read_text(encoding="utf-8"))
    dst = json.loads(Path(a.to).read_text(encoding="utf-8"))
    name, swapped, entry = resolve(a.relationship)
    if swapped:
        src, dst = dst, src
        print(f"note: '{a.relationship}' is the inverse form; stored as '{name}' with the ends swapped.", file=sys.stderr)
    if src["anchorIdentityHash"] == dst["anchorIdentityHash"]:
        die("both ends are the same passage")
    ds, dt = src.get("datePublished"), dst.get("datePublished")
    if name == "extends" and ds and dt and ds < dt:
        die(f"'extends' needs the source to be later than the target ({ds} is before {dt})")
    argument = check_argument(name, json.loads(Path(a.argument).read_text(encoding="utf-8")))
    fields = [f for f in argument if f not in ("@type", "relationship")]
    explanation = ws(a.explanation or " ".join(f"{field_label(f)}: {argument[f].rstrip('.')}." for f in fields))
    proof = {"@type": "RelationshipProof", "from": end_proof(src), "to": end_proof(dst), "argument": argument}
    # "prover" and "signature" are added when the bridge is submitted, by the account that signs it.
    bridge = {"@context": "https://brc222.org/schema", "@type": "OrdinalBridge",
              "from": to_brc222_end(src), "to": to_brc222_end(dst),
              "relationship": name, "explanation": explanation, "proof": proof}
    canopi = {"source_url": src["pageUrl"], "source_anchor_json": json.dumps(src, ensure_ascii=False),
              "target_url": dst["pageUrl"], "target_anchor_json": json.dumps(dst, ensure_ascii=False),
              "relationship": name, "explanation": explanation, "source_app": "brc222-bridge-skill",
              "proof_json": json.dumps(proof, ensure_ascii=False)}
    label = entry.get("label", name)
    print(f"reads: \"{src['textQuote']['exact'][:60]}...\" {label} \"{dst['textQuote']['exact'][:60]}...\"",
          file=sys.stderr)
    return {"brc222": bridge, "canopi": canopi}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("resolve")
    r.add_argument("relationship")
    an = sub.add_parser("anchor")
    an.add_argument("--url", required=True)
    an.add_argument("--exact", required=True)
    an.add_argument("--prefix", default="")
    an.add_argument("--suffix", default="")
    an.add_argument("--instance", type=int, default=0, help="which occurrence of the quote, from 0")
    an.add_argument("--title")
    an.add_argument("--author")
    an.add_argument("--date", help="publication date, YYYY-MM-DD")
    an.add_argument("--fetch", action="store_true", help="download the page and check the quote is on it")
    an.add_argument("--archive", action="store_true", help="ask the Wayback Machine for a snapshot")
    an.add_argument("--snapshot", help="URL of a snapshot you already have")
    b = sub.add_parser("build")
    b.add_argument("--from", dest="from_", required=True)
    b.add_argument("--to", required=True)
    b.add_argument("--relationship", required=True)
    b.add_argument("--argument", required=True, help="JSON file with the relationship argument")
    b.add_argument("--explanation", help="defaults to the argument written out as sentences")
    tp = sub.add_parser("template")
    tp.add_argument("relationship")
    v = sub.add_parser("vocab")
    v.add_argument("--update", action="store_true", help="refresh the local copy from brc222.org")
    a = ap.parse_args()

    if a.cmd == "resolve":
        name, swapped, entry = resolve(a.relationship)
        print(json.dumps({"canonical": name, "swapEnds": swapped, "definition": entry["definition"]}, indent=2))
    elif a.cmd == "template":
        name, swapped, _ = resolve(a.relationship)
        t = load_templates()
        if swapped:
            print(f"note: write the argument for '{name}'; the fields are named by role, so it reads the same from"
                  f" either end.", file=sys.stderr)
        print(json.dumps({"relationship": name, "fields": {**t["common"], **t["templates"][name]["fields"]},
                          "verifierChecks": t["templates"][name]["verifierChecks"]}, indent=2))
    elif a.cmd == "anchor":
        print(json.dumps(make_anchor(a), indent=2, ensure_ascii=False))
    elif a.cmd == "build":
        print(json.dumps(build(a), indent=2, ensure_ascii=False))
    elif a.cmd == "vocab":
        if a.update:
            req = urllib.request.Request(VOCAB_URL, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.loads(resp.read())
            VOCAB_PATH.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        vocab = load_vocab()
        print(f"vocabulary {vocab['version']} ({vocab['dateModified']}):")
        for e in vocab["relationships"]:
            print(f"  {e['name']:<18} {'(symmetric)' if e.get('symmetric') else e['inverse']:<14} {e['definition']}")


if __name__ == "__main__":
    main()
