"""Minimal HTTP API for the fresher job feed.

Run:  python app.py
Then: GET http://localhost:8000/jobs?city=Pune&q=analyst
"""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

from jobfeed.feed import load, search

DATA_PATH = "data/jobs.json"


class JobFeedHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path != "/jobs":
            self._send_json({"error": "not found"}, status=404)
            return

        params = parse_qs(parsed.query)
        city = params.get("city", [None])[0]
        q = params.get("q", [None])[0]
        jobs = search(load(DATA_PATH), city=city, role_contains=q)
        self._send_json(jobs)

    def _send_json(self, payload, status=200):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        pass


def main():
    server = ThreadingHTTPServer(("0.0.0.0", 8000), JobFeedHandler)
    print("Serving on http://localhost:8000/jobs")
    server.serve_forever()


if __name__ == "__main__":
    main()
