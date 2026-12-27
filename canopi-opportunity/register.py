#!/usr/bin/env python3
"""Store and find Canopi opportunity analyses in the estate knowledge graph.

  register.py add <folder | registry-entry.json>   store the whole analysis (entry, evaluation, every other file)
  register.py get <slug> [--out <folder>]          print the evaluation, or restore every stored file into <folder>
  register.py search "<words>"                     search stored analyses
  register.py list                                 one line per analysis

The graph is the only shared record. Nothing here touches a git repo:
Bridgit-DAO/canopi-sdk is public and partner evaluations must never be pushed to it.

Graph: estate memory at ESTATE_MEMORY_URL (default http://127.0.0.1:8791),
collection `canopi-opportunities`. One analysis is several nodes:
  canopi-opportunity:<slug>                  the entry (verdict, package, blockers, decisions)
  canopi-opportunity:<slug>:evaluation       evaluation.md, whole
  canopi-opportunity:<slug>:file:<relpath>   every other text file in the folder (drafts, dp-submission.md); "/" is stored as "~"
Re-running `add` updates the same nodes. The API has no delete: a file removed
from the folder stays in the graph until someone removes it on the graph host.
Token: ~/.config/estate-memory/token (never printed).
"""
import json, os, sys, urllib.request

API = os.environ.get("ESTATE_MEMORY_URL", "http://127.0.0.1:8791")
COLLECTION = "canopi-opportunities"
PREFIX = "canopi-opportunity:"
REQUIRED = ["slug", "name", "links", "evaluated", "verdict", "summary", "surfaces", "status"]
SURFACES = {"smart-tag", "tablication", "events", "meta-domain", "community", "white-label", "extension", "assistant"}
STATUSES = {"evaluated", "go", "building", "built", "parked", "passed"}
TEXT_EXT = {".md", ".json", ".txt", ".html", ".js", ".mjs", ".css", ".csv", ".yml", ".yaml"}
MAX_FILE = 400_000  # bytes; larger files are refused, not truncated
HEADER_END = "\n-----\n"


def token():
    t = os.environ.get("ESTATE_MEMORY_TOKEN")
    if t:
        return t.strip()
    with open(os.path.expanduser("~/.config/estate-memory/token")) as f:
        return f.read().strip()


def call(path, body):
    req = urllib.request.Request(API + path, method="POST")
    req.add_header("Authorization", "Bearer " + token())
    req.add_header("Content-Type", "application/json")
    with urllib.request.urlopen(req, json.dumps(body).encode(), timeout=60) as r:
        return json.load(r)


def remember(node_id, title, body, tags):
    out = call("/remember", {"id": node_id, "title": title, "body": body,
                             "tags": sorted(set(tags)), "collections": [COLLECTION]})
    m = out.get("memory", {})
    if m.get("id") != node_id or m.get("body") != body:
        sys.exit(f"graph did not store {node_id} intact")
    return m


def recall(query, limit=40):
    return call("/recall", {"query": query, "collections": [COLLECTION], "limit": limit}).get("hits", [])


def entry_text(e):
    lines = [
        f"Canopi opportunity: {e['name']} ({e['slug']})",
        f"Verdict: {e['verdict']}" + (f" {e['score']}/30" if e.get("score") is not None else ""),
        f"Status: {e['status']}",
        f"Evaluated: {e['evaluated']}",
        f"Links: {' '.join(e['links'])}",
        "",
        e["summary"],
        "",
        f"Surfaces: {', '.join(e['surfaces'])}",
    ]
    for key, label in [("package", "Recommended package"), ("dps_advanced", "DPs advanced"),
                       ("dps_at_risk", "DPs at risk"), ("blockers", "Blockers"),
                       ("owner_decisions", "Owner decisions pending")]:
        if e.get(key):
            lines.append(f"{label}: " + "; ".join(e[key]))
    if e.get("source_lead"):
        lines.append(f"Lead: {e['source_lead']}")
    if e.get("module_pr"):
        lines.append(f"Module PR: {e['module_pr']}")
    lines.append(f"Full evaluation: graph node {PREFIX}{e['slug']}:evaluation "
                 f"(register.py get {e['slug']})")
    return "\n".join(lines)


def folder_files(folder):
    out = []
    for root, dirs, files in os.walk(folder):
        dirs[:] = [d for d in dirs if not d.startswith(".") and d != "node_modules"]
        for name in sorted(files):
            full = os.path.join(root, name)
            rel = os.path.relpath(full, folder)
            if name.startswith(".") or rel == "registry-entry.json":
                continue
            if os.path.splitext(name)[1].lower() not in TEXT_EXT:
                print(f"skipped (not a text file): {rel}")
                continue
            if os.path.getsize(full) > MAX_FILE:
                sys.exit(f"{rel} is over {MAX_FILE} bytes; shorten it or keep it out of the folder")
            out.append(rel)
    return sorted(out)


def add(path):
    path = os.path.expanduser(path)
    folder = path if os.path.isdir(path) else os.path.dirname(os.path.abspath(path))
    with open(os.path.join(folder, "registry-entry.json")) as f:
        e = json.load(f)
    missing = [k for k in REQUIRED if not e.get(k)]
    if missing:
        sys.exit(f"missing fields: {', '.join(missing)}")
    bad = set(e["surfaces"]) - SURFACES
    if bad:
        sys.exit(f"unknown surfaces: {', '.join(sorted(bad))} (allowed: {', '.join(sorted(SURFACES))})")
    if e["status"] not in STATUSES:
        sys.exit(f"unknown status {e['status']} (allowed: {', '.join(sorted(STATUSES))})")
    files = folder_files(folder)
    if "evaluation.md" not in files:
        sys.exit(f"no evaluation.md in {folder}: the graph must hold the whole analysis, not only the entry")
    slug = e["slug"]
    base = ["canopi-opportunity", slug]
    tags = base + ["verdict-" + e["verdict"].lower(), "status-" + e["status"]]
    tags += ["surface-" + s for s in e["surfaces"]]
    tags += [d.lower() for d in e.get("dps_advanced", []) + e.get("dps_at_risk", [])]
    remember(PREFIX + slug, f"Canopi opportunity: {e['name']}: {e['verdict']} ({e['status']})",
             entry_text(e) + HEADER_END + json.dumps(e, indent=2, ensure_ascii=False), tags)
    print(f"graph: {PREFIX}{slug} (entry)")
    for rel in files:
        with open(os.path.join(folder, rel), encoding="utf-8") as f:
            text = f.read()
        if rel == "evaluation.md":
            node, kind = f"{PREFIX}{slug}:evaluation", "evaluation"
        else:
            node, kind = f"{PREFIX}{slug}:file:{rel.replace(os.sep, '~')}", "file"  # "/" in an id breaks the server's mirror file
        header = f"Canopi opportunity {kind}: {e['name']} ({slug})\nFile: {rel}"
        remember(node, f"Canopi opportunity {kind}: {e['name']}: {rel}", header + HEADER_END + text,
                 base + ["canopi-opportunity-" + kind])
        print(f"graph: {node} ({len(text)} chars)")
    print(f"stored {len(files) + 1} nodes for {slug}; check with: register.py get {slug}")


def nodes_for(slug):
    want = PREFIX + slug
    found = {}
    for q in (slug, f"Canopi opportunity {slug}", f"Canopi opportunity evaluation {slug}",
              f"Canopi opportunity file {slug}"):
        for h in recall(q):
            if h.get("id") == want or str(h.get("id", "")).startswith(want + ":"):
                found[h["id"]] = h
    return found


def payload(hit):
    body = hit.get("body", "")
    return body.split(HEADER_END, 1)[1] if HEADER_END in body else body


def get(slug, out=None):
    found = nodes_for(slug)
    if not found:
        sys.exit(f"nothing stored for {slug}")
    ev = found.get(f"{PREFIX}{slug}:evaluation")
    if not out:
        if not ev:
            sys.exit(f"{slug} has an entry but no evaluation node (stored before 2026-12-27?): "
                     + ", ".join(sorted(found)))
        print(payload(ev))
        return
    out = os.path.expanduser(out)
    for node_id, hit in sorted(found.items()):
        rest = node_id[len(PREFIX + slug):]
        if rest == "":
            rel = "registry-entry.json"
            if HEADER_END not in hit.get("body", ""):
                print("entry node has no stored JSON (old format); registry-entry.json not restored")
                continue
        elif rest == ":evaluation":
            rel = "evaluation.md"
        elif rest.startswith(":file:"):
            rel = rest[len(":file:"):].replace("~", os.sep)
        else:
            continue
        dest = os.path.normpath(os.path.join(out, rel))
        if not dest.startswith(os.path.normpath(out) + os.sep):
            sys.exit(f"refusing to write outside {out}: {rel}")
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, "w", encoding="utf-8") as f:
            text = payload(hit)
            f.write(text + ("\n" if rel == "registry-entry.json" and not text.endswith("\n") else ""))
        print(f"restored {dest}")


def is_entry(hit):
    i = str(hit.get("id", ""))
    return i.startswith(PREFIX) and ":" not in i[len(PREFIX):]


def show(hits):
    for h in hits:
        print(f"- {h.get('title')}  [{h.get('id')}]  updated {str(h.get('updated_at', ''))[:10]}")


def search(q):
    hits = recall(q, 20)
    print(f"graph ({len(hits)} hits):")
    show(hits)


def list_all():
    show(sorted((h for h in recall("canopi-opportunity") if is_entry(h)), key=lambda h: h["id"]))


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 2 and a[0] == "add":
        add(a[1])
    elif len(a) == 2 and a[0] == "get":
        get(a[1])
    elif len(a) == 4 and a[0] == "get" and a[2] == "--out":
        get(a[1], a[3])
    elif len(a) >= 2 and a[0] == "search":
        search(" ".join(a[1:]))
    elif a == ["list"]:
        list_all()
    else:
        sys.exit(__doc__)
