import json
import os, subprocess, tempfile, time, secrets, httpx as requests, threading, http.server, functools
from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path.cwd()
key = secrets.token_hex(32)
url = "http://localhost:8000"
with tempfile.TemporaryDirectory() as d, sync_playwright() as p:
    server = http.server.ThreadingHTTPServer(
        ("127.0.0.1", 3000),
        functools.partial(
            http.server.SimpleHTTPRequestHandler, directory=root / "web/dist"
        ),
    )
    threading.Thread(target=server.serve_forever, daemon=True).start()

    def start():
        proc = subprocess.Popen(
            ["python", "-m", "uvicorn", "main:app", "--port", "8000"],
            cwd=d,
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
        token = requests.post(
            url + "/auth/signup",
            json=dict(email="test@invalid.local", password=secrets.token_hex()),
        ).json()["token"]
        b = p.chromium.launch(
            executable_path="/usr/bin/chromium", args=["--no-sandbox"]
        )
        page = b.new_page(viewport=dict(width=1600, height=960))
        page.set_default_timeout(4500)
        page.route(
            "**/*",
            lambda r: (
                r.continue_()
                if r.request.url.startswith(
                    ("http://localhost:3000/", "http://localhost:8000/")
                )
                else r.abort()
            ),
        )
        page.add_init_script("localStorage.setItem('openflow_token','" + token + "')")
        page.goto("http://localhost:3000/")
        page.wait_for_timeout(450)
        page.get_by_text("Get started", exact=True).first.click()
        page.get_by_text("Skip", exact=True).click()
        page.get_by_text("Product Photo", exact=True).first.click()
        page.get_by_text("Executar tarefa", exact=True).click()
        page.get_by_text("Na fila", exact=False).first.wait_for()
        proc.terminate()
        proc.wait()
        proc = start()
        page.reload()
        page.get_by_text("Get started", exact=True).first.click()
        page.get_by_text("Product Photo", exact=True).first.click()
        page.get_by_text("Na fila", exact=False).first.wait_for()
        headers = {"Authorization": "Bearer " + key}
        task = requests.post(url + "/studio/claim", headers=headers).json()
        assert task["canvas"] == {"count": 3, "edges": [[0, 1], [1, 2]]}
        if os.getenv("STUDIO_MANUAL_N8N") == "1":
            # Only non-sensitive graph data crosses the manual test boundary.
            print(
                "CANVAS",
                json.dumps({k: task[k] for k in ("id", "task", "canvas")}),
                flush=True,
            )
            answer = json.loads(input())
            assert answer["id"] == task["id"] and type(answer["acyclic"]) is bool
            report = {"lease": task["lease"], "acyclic": answer["acyclic"]}
        else:
            report = json.loads(
                subprocess.check_output(
                    ["node", "integrations/n8n/check.cjs", "--stdin"],
                    input=json.dumps(task).encode(),
                )
            )
        assert (
            requests.post(
                url + "/studio/jobs/" + task["id"] + "/result",
                headers=headers,
                json=report,
            ).status_code
            == 200
        )
        page.get_by_text("Conexões válidas", exact=False).first.wait_for()
        assert task["id"][:8] in page.locator("body").inner_text()
        print("PASS", task["id"][:8])
    finally:
        proc.terminate()
        proc.wait()
