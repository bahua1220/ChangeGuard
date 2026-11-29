"""Check consent and actual outbound AI JSON using only the synthetic demo."""

import argparse
from contextlib import closing
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import threading

from playwright.sync_api import expect, sync_playwright


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", default="http://127.0.0.1:8501")
    parser.add_argument("--channel", default="msedge")
    args = parser.parse_args()
    seen = []
    unexpected_requests = []
    may_send = threading.Event()

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            if not may_send.is_set():
                unexpected_requests.append(self.path)
            body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            payload = json.loads(body["messages"][1]["content"])
            seen.append(payload)
            ref = payload["commits"][0]["files"][0]["evidence_id"]
            result = {"highlights": [{"text": "本机模拟摘要，供发送数据验收。", "evidence_ids": [ref]}], "limitations": ["合成数据、本机服务，无付费模型调用。"]}
            response = json.dumps({"choices": [{"message": {"content": json.dumps(result, ensure_ascii=False)}}]}, ensure_ascii=False).encode()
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
    checks = []
    expect.set_options(timeout=30000)
    output = Path(__file__).resolve().parents[1] / "work/browser"
    output.mkdir(parents=True, exist_ok=True)
    try:
        with sync_playwright() as p:
            with closing(p.chromium.launch(channel=args.channel, headless=True)) as browser:
                for selected in (False, True):
                    with closing(browser.new_context(viewport={"width": 1500, "height": 1100})) as context:
                        page = context.new_page()
                        page.goto(args.url)
                        page.get_by_role("button", name="载入演示仓库", exact=True).click(timeout=60000)
                        expect(page.get_by_test_id("stMetricValue").first).to_have_text("18", timeout=90000)
                        page.get_by_text("分析快照与数据边界", exact=True).wait_for(state="attached", timeout=60000)
                        settings = page.get_by_test_id("stSidebar").get_by_test_id("stExpander").filter(has_text="AI 模型设置")
                        settings.locator("summary").click()
                        settings.get_by_role("textbox", name="API Base URL", exact=True).fill(f"http://127.0.0.1:{server.server_port}/v1")
                        settings.get_by_role("textbox", name="API Base URL", exact=True).press("Enter")
                        settings.get_by_role("textbox", name="模型名称", exact=True).fill("local-disclosure-fixture")
                        settings.get_by_role("textbox", name="模型名称", exact=True).press("Enter")
                        expect(page.get_by_test_id("stApp")).to_have_attribute("data-test-script-state", "notRunning")
                        if selected:
                            authors = page.get_by_role("combobox", name="开发者", exact=True)
                            authors.fill("Alice")
                            page.get_by_role("option", name="Alice · alice@example.test", exact=True).click()
                            page.keyboard.press("Escape")
                        page.get_by_role("tab", name="Sprint 报告", exact=True).click()
                        panel = page.get_by_role("tabpanel", name="Sprint 报告")
                        expect(panel.get_by_text("结构化作者姓名、邮箱及作者筛选标识不发送", exact=False)).to_be_visible()
                        before = len(checks)
                        button = panel.get_by_role("button", name="生成 AI 摘要", exact=True)
                        expect(button).to_be_disabled()
                        assert len(seen) == before, "Request sent before consent"
                        panel.get_by_text("复用相同输入的 AI 摘要缓存", exact=True).click()
                        expect(panel.get_by_role("checkbox", name="复用相同输入的 AI 摘要缓存", exact=True)).not_to_be_checked()
                        expect(page.get_by_test_id("stApp")).to_have_attribute("data-test-script-state", "notRunning")
                        consent = panel.get_by_role("checkbox", name="我已检查发送数据", exact=False)
                        consent.focus()
                        consent.press("Space")
                        try:
                            expect(consent).to_be_checked()
                            expect(button).to_be_enabled()
                        except Exception:
                            page.screenshot(path=str(output / "ai-disclosure-failure.png"), full_page=True)
                            state = {"model": settings.get_by_role("textbox", name="模型名称", exact=True).input_value(),
                                     "base_url": settings.get_by_role("textbox", name="API Base URL", exact=True).input_value(),
                                     "consent": consent.is_checked(), "button_enabled": button.is_enabled()}
                            (output / "ai-disclosure-failure.json").write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
                            raise
                        may_send.set()
                        button.click()
                        expect(panel.get_by_text("摘要已生成；提交与文件引用已校验，文字结论仍需核查。", exact=True)).to_be_visible()
                        assert len(seen) == before + 1
                        may_send.clear()
                        assert not unexpected_requests, "AI request outside the consented button action"
                        payload = seen[-1]
                        assert payload["scope"]["author_filter_applied"] is selected
                        assert payload["scope"]["selected_author_identities"] == int(selected)
                        assert "authors" not in payload["scope"]
                        serialized = json.dumps(payload)
                        assert all(address not in serialized for address in ("alice@example.test", "bob@example.test", "chen@example.test"))
                        # A changed range must require fresh consent, with no automatic request.
                        panel.screenshot(path=str(output / f"ai-disclosure-{int(selected)}.png"))
                        page.get_by_test_id("stMain").evaluate("el => el.scrollTo({top:0, behavior:'instant'})")
                        page.get_by_role("combobox", name="选择 Sprint", exact=True).click()
                        page.get_by_role("option", name="Sprint 1", exact=True).click()
                        expect(panel.get_by_role("textbox", name="报告名称", exact=True)).to_have_value("Sprint 1 变化报告")
                        expect(panel.get_by_role("checkbox", name="我已检查发送数据", exact=False)).not_to_be_checked()
                        expect(button).to_be_disabled()
                        assert len(seen) == before + 1
                        assert not unexpected_requests
                        checks.append({"author_filter": selected, "request_count": 1, "scope": payload["scope"], "consent_gate": "passed", "changed_scope_requires_consent": "passed"})
        (output / "ai-disclosure-requests.json").write_text(json.dumps(seen, ensure_ascii=False, indent=2), encoding="utf-8")
        (output / "ai-disclosure-results.json").write_text(json.dumps(checks, ensure_ascii=False, indent=2), encoding="utf-8")
        print("AI disclosure browser acceptance passed: filtered/unfiltered payload, consent gate, scope-change consent; local fixture only.")
    finally:
        (output / "ai-disclosure-requests.json").write_text(json.dumps(seen, ensure_ascii=False, indent=2), encoding="utf-8")
        server.shutdown()
        server.server_close()
        thread.join(timeout=2)


if __name__ == "__main__":
    main()
