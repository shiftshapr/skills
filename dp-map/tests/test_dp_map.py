"""Run: python3 -m unittest discover -s dp-map/tests  (from the repo root). Standard library only."""
import io
import json
import os
import subprocess
import sys
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

SCRIPT = os.path.join(os.path.dirname(__file__), "..", "scripts", "dp_map.py")
KEY = "dpm_test_key_0123456789"
JOB = "11111111-2222-3333-4444-555555555555"


class Fake(BaseHTTPRequestHandler):
    mode = "complete"
    posted = []

    def log_message(self, *a):
        pass

    def _send(self, status, body, ctype="application/json", headers=None):
        data = body if isinstance(body, bytes) else json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        for k, v in (headers or {}).items():
            self.send_header(k, v)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _auth(self):
        return self.headers.get("Authorization") == f"Bearer {KEY}"

    def do_POST(self):
        if not self._auth():
            return self._send(401, {"error": "Missing or invalid API key"})
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        Fake.posted.append(body)
        if Fake.mode == "ratelimited":
            return self._send(429, {"error": "Rate limit"}, headers={"Retry-After": "30"})
        self._send(202, {"job_id": JOB, "status": "queued", "status_url": f"/api/dp/map/{JOB}", "events_url": f"/api/dp/map/{JOB}/events"})

    def do_GET(self):
        if not self._auth():
            return self._send(401, {"error": "nope"})
        if self.path.endswith("/events"):
            final = "unverifiable" if Fake.mode == "unverifiable" else "result"
            sse = "".join(
                f"id: {i}\nevent: step\ndata: {json.dumps({'type': 'step', 'id': s, 'status': 'done'})}\n\n"
                for i, s in enumerate(["received", "read", "search", "think"], 1)
            ) + f"id: 9\nevent: {final}\ndata: {{}}\n\n"
            return self._send(200, sse.encode(), ctype="text/event-stream")
        if Fake.mode == "unverifiable":
            return self._send(200, {"job_id": JOB, "status": "unverifiable", "reason": "timed out after 180 s"})
        self._send(200, {"job_id": JOB, "status": "complete", "matches": [{"dp": "DP13", "relation": "supports"}], "proposals": []})


class DpMapScriptTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), Fake)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.base = f"http://127.0.0.1:{cls.server.server_address[1]}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()

    def run_script(self, args, env_extra=None, stdin=None):
        env = {k: v for k, v in os.environ.items() if not k.startswith("DP_MAP_")}
        env.update(env_extra if env_extra is not None else {"DP_MAP_URL": self.base, "DP_MAP_KEY": KEY})
        return subprocess.run([sys.executable, SCRIPT, *args], env=env, input=stdin, capture_output=True, text=True, timeout=30)

    def setUp(self):
        Fake.mode = "complete"
        Fake.posted = []

    def test_refuses_without_url_and_does_not_guess(self):
        r = self.run_script(["--kind", "question", "--text", "Which DPs?"], env_extra={})
        self.assertEqual(r.returncode, 3)
        self.assertIn("DP_MAP_URL is not set", r.stderr)
        self.assertEqual(r.stdout, "")
        self.assertEqual(Fake.posted, [])

    def test_refuses_without_key(self):
        r = self.run_script(["--kind", "question", "--text", "Which DPs?"], env_extra={"DP_MAP_URL": self.base})
        self.assertEqual(r.returncode, 3)
        self.assertIn("DP_MAP_KEY is not set", r.stderr)

    def test_complete_run_prints_progress_and_the_job(self):
        r = self.run_script(["--kind", "transcript", "--file", "-", "--dp-focus", "13, 14", "--max-proposals", "2"], stdin="We cap tool calls at runtime.")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("Finding candidate properties ... done", r.stderr)
        job = json.loads(r.stdout)
        self.assertEqual(job["status"], "complete")
        self.assertEqual(job["matches"][0]["dp"], "DP13")
        sent = Fake.posted[0]
        self.assertEqual(sent["input"], {"kind": "transcript", "content": "We cap tool calls at runtime."})
        self.assertEqual(sent["dp_focus"], ["13", "14"])
        self.assertEqual(sent["max_proposals"], 2)
        self.assertNotIn(KEY, r.stdout + r.stderr)

    def test_unverifiable_exits_2_with_the_reason(self):
        Fake.mode = "unverifiable"
        r = self.run_script(["--kind", "text", "--text", "Some text to map here."])
        self.assertEqual(r.returncode, 2)
        self.assertIn("unverifiable: timed out", r.stderr)

    def test_rate_limit_is_reported_with_the_wait(self):
        Fake.mode = "ratelimited"
        r = self.run_script(["--kind", "text", "--text", "Some text to map here."])
        self.assertEqual(r.returncode, 4)
        self.assertIn("Try again in 30 s", r.stderr)

    def test_bad_key_is_refused(self):
        r = self.run_script(["--kind", "text", "--text", "Some text to map here."], env_extra={"DP_MAP_URL": self.base, "DP_MAP_KEY": "wrong_key_0123456789"})
        self.assertEqual(r.returncode, 4)
        self.assertIn("401", r.stderr)


if __name__ == "__main__":
    unittest.main()
