import copy
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest

from repolens.analytics import filter_frames, frames
from repolens.reports import build_ai_payload, generate_ai_report, summary_key


@pytest.mark.parametrize("authors", [[], ["alice@example.test"]])
def test_actual_http_request_excludes_structured_identity_fields(snapshot, authors, monkeypatch):
    monkeypatch.setenv("NO_PROXY", "127.0.0.1,localhost,::1")
    monkeypatch.setenv("no_proxy", "127.0.0.1,localhost,::1")
    commits, changes = frames(snapshot)
    start, end = min(commits["date"]), max(commits["date"])
    selected, files = filter_frames(commits, changes, start, end, authors)
    context = {"title": "private-title-canary", "authors": authors, "modules": [],
               "start": str(start), "end": str(end), "timezone": "Asia/Shanghai",
               "sprint": {"name": "private-sprint-canary", "repo_key": "private-local-path-canary"}}
    original = copy.deepcopy(context)
    payload = build_ai_payload(selected, files, context)
    seen = []

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            seen.append(json.loads(body["messages"][1]["content"]))
            ref = seen[-1]["commits"][0]["files"][0]["evidence_id"]
            result = {"highlights": [{"text": "本机测试摘要", "evidence_ids": [ref]}], "limitations": []}
            response = json.dumps({"choices": [{"message": {"content": json.dumps(result)}}]}).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(response)))
            self.end_headers()
            self.wfile.write(response)

        def log_message(self, *_):
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        assert generate_ai_report(payload, f"http://127.0.0.1:{server.server_port}/v1", "local-fixture", "")["mode"] == "ai"
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=2)
    assert len(seen) == 1
    assert seen[0]["scope"] == {
        "start": str(start), "end": str(end), "timezone": "Asia/Shanghai", "modules": [],
        "author_filter_applied": bool(authors), "selected_author_identities": len(authors),
    }
    assert seen[0]["statistics"]["commits"] == len(selected)
    serialized = json.dumps(seen[0])
    for canary in ["alice@example.test", "bob@example.test", "chen@example.test", "private-title-canary", "private-sprint-canary", "private-local-path-canary"]:
        assert canary not in serialized
    assert context == original  # Local reports retain their author/sprint context.


def test_raw_repository_text_is_not_claimed_to_be_anonymized(snapshot):
    changed = copy.deepcopy(snapshot)
    changed["commits"][0]["message"] = "Contact raw-text-canary@example.test"
    serialized = json.dumps(build_ai_payload(*frames(changed)))
    assert "raw-text-canary@example.test" in serialized


def test_scope_changes_invalidate_summary_cache(snapshot):
    commits, changes = frames(snapshot)
    context = {"start": "2026-11-09", "end": "2026-11-22", "timezone": "Asia/Shanghai", "modules": [], "authors": []}
    first = build_ai_payload(commits, changes, context)
    context["authors"] = ["alice@example.test"]
    second = build_ai_payload(commits, changes, context)
    assert summary_key(first, "http://localhost/v1", "test") != summary_key(second, "http://localhost/v1", "test")
