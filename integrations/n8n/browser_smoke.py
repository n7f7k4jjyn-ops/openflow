import json
import os, subprocess, tempfile, time, secrets, httpx as requests
from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path.cwd()
key = secrets.token_hex(32)
url = "http://localhost:8000"
with tempfile.TemporaryDirectory() as d, sync_playwright() as p:
    server = subprocess.Popen(
        [
            "node_modules/.bin/vite",
            "preview",
            "--host",
            "127.0.0.1",
            "--port",
            "3000",
            "--strictPort",
        ],
        cwd=root / "web",
        stdin=subprocess.DEVNULL,
    )

    def start():
        proc = subprocess.Popen(
            ["python", "-m", "uvicorn", "main:app", "--port", "8000"],
            cwd=d,
            stdin=subprocess.DEVNULL,
            env=dict(
                os.environ,
                STUDIO_JOBS="1",
                JWT_SECRET=secret,
                STUDIO_QUEUE_TOKEN=key,
                PYTHONPATH=str(root / "backend")
                + ":"
                + os.environ.get("PYTHONPATH", ""),
            ),
        )
        time.sleep(1.2)
        assert proc.poll() is None
        return proc

    secret = secrets.token_hex(32)
    proc = start()
    try:
        password = secrets.token_hex()
        assert (
            requests.post(
                url + "/auth/signup",
                json=dict(email="test@invalid.local", password=password),
            ).status_code
            == 200
        )
        b = p.chromium.launch(
            executable_path="/usr/bin/chromium", args=["--no-sandbox"]
        )
        page = b.new_page(viewport=dict(width=1600, height=960))
        page.set_default_timeout(4500)
        page.route(
            "**/*",
            lambda r: (
                r.continue_()
                if r.request.url.startswith("http://127.0.0.1:3000/")
                else r.abort()
            ),
        )
        assert server.poll() is None
        page.goto("http://127.0.0.1:3000/")
        page.wait_for_timeout(450)
        landing_text = page.locator("body").inner_text()
        assert "OpenFlow" in landing_text
        assert "OpenClaw" not in landing_text
        page.get_by_text("Get started", exact=True).first.click()
        page.get_by_text("Skip", exact=True).click()
        page.get_by_text("Product Photo", exact=True).first.click()
        page.get_by_title("Projects", exact=True).click()
        page.get_by_placeholder("Email", exact=True).fill("test@invalid.local")
        page.get_by_placeholder("Password", exact=True).fill(password)
        with page.expect_response("**/api/auth/login") as login:
            page.get_by_text("Login", exact=True).click()
        assert login.value.status == 200
        page.get_by_placeholder("Project name", exact=True).wait_for()
        page.get_by_title("Projects", exact=True).click()
        receipt = os.getenv("STUDIO_TEST_DRIVE") == "1"
        if receipt:
            page.get_by_label("Comprovante no Drive").check()
        with page.expect_response("**/api/studio/jobs") as submission:
            page.get_by_text("Executar tarefa", exact=True).click()
        assert submission.value.status == 202
        submitted = submission.value.json()["id"]
        page.get_by_text("Na fila", exact=False).first.wait_for()
        proc.terminate()
        proc.wait()
        proc = start()
        page.reload()
        page.get_by_text("Get started", exact=True).first.click()
        page.get_by_text("Product Photo", exact=True).first.click()
        page.get_by_text("Na fila", exact=False).first.wait_for()
        from dispatch import process_one

        seen = []
        records = []

        def send(payload):
            assert payload["canvas"] == {"count": 3, "edges": [[0, 1], [1, 2]]}
            assert payload["id"] == submitted
            assert payload.get("saveReceipt", False) == receipt
            seen.append(payload["id"])
            if os.getenv("STUDIO_MANUAL_N8N") == "1":
                print("CANVAS", json.dumps(payload), flush=True)
                # Keep Playwright's routing loop alive during the external round trip.
                import select
                import sys

                deadline = time.monotonic() + 52
                while not select.select([sys.stdin], [], [], 0)[0]:
                    assert time.monotonic() < deadline, "Connector timeout"
                    page.wait_for_timeout(100)
                answer = json.loads(input())
                records.append(answer)
                return answer
            result = json.loads(
                subprocess.check_output(
                    ["node", "integrations/n8n/check.cjs", "--stdin"],
                    input=json.dumps({**payload, "lease": "0" * 32}).encode(),
                )
            )
            return {"id": payload["id"], "acyclic": result["acyclic"]}

        with requests.Client(trust_env=False) as client:
            assert process_one(client, url, key, send) == "valid"
        assert len(seen) == 1
        page.set_default_timeout(12000)
        page.get_by_text("Conexões válidas", exact=False).first.wait_for()
        assert seen[0][:8] in page.locator("body").inner_text()
        if receipt:
            link = page.get_by_text("Ver comprovante no Drive", exact=True)
            assert (
                link.get_attribute("href")
                == "https://drive.google.com/file/d/" + records[0]["receipt"] + "/view"
            )
            assert link.get_attribute("href").startswith(
                "https://drive.google.com/file/d/"
            )
        print("PASS", seen[0][:8])
    finally:
        server.terminate()
        server.wait()
        proc.terminate()
        proc.wait()
