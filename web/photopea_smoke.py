"""Exercise the Photopea adapter in Chromium, with synthetic local inputs."""

import functools, http.server, threading, subprocess, tempfile, json
from pathlib import Path
from playwright.sync_api import sync_playwright


def ff(*args):
    subprocess.run(["ffmpeg", "-v", "error", "-xerror", *args], check=True)


with tempfile.TemporaryDirectory() as tmp, sync_playwright() as p:
    root = Path(tmp)
    server = http.server.ThreadingHTTPServer(
        ("127.0.0.1", 0),
        functools.partial(
            http.server.SimpleHTTPRequestHandler,
            directory=Path(__file__).parent / "dist",
        ),
    )
    threading.Thread(target=server.serve_forever, daemon=True).start()
    origin = "http://127.0.0.1:" + str(server.server_port)
    b = p.chromium.launch(executable_path="/usr/bin/chromium")
    page = b.new_page(viewport={"width": 1600, "height": 940})
    page.set_default_timeout(6000)
    page.on("pageerror", lambda e: print("PAGE", e))
    page.on("console", lambda m: print(m.text[:160]) if m.type == "error" else None)
    import os

    live = os.environ.get("PHOTOPEA_LIVE") == "1"

    def route(r):
        if r.request.url.startswith(origin + "/"):
            return r.continue_()
        if r.request.url.startswith("https://www.photopea.com/"):
            if live:
                return r.continue_()
            return r.fulfill(
                content_type="text/html",
                body="""<script>
            let copy;
            onmessage=e=>{
                if(e.data instanceof ArrayBuffer) {copy=e.data; parent.postMessage("done",e.origin)}
                else if(e.data==='app.activeDocument.saveToOE("png");') parent.postMessage(copy,e.origin)
            };
            parent.postMessage('done','*');
            </script>""",
            )
        return r.abort()

    page.route("**/*", route)
    page.goto(origin)
    page.get_by_text("Get started", exact=True).first.click()
    page.get_by_text("Skip", exact=True).click()
    page.get_by_text("New Project", exact=True).first.click()

    page.get_by_title("Gallery view", exact=True).click()
    image = root / "synthetic.png"
    ff("-f", "lavfi", "-i", "testsrc=s=320x180", "-frames:v", "1", str(image))
    original = image.read_bytes()
    page.get_by_label("Importar para Photopea").set_input_files(str(image))
    assert page.locator("iframe[title='Editor Photopea']").count() == 0
    page.get_by_text("Enviar cópia ao Photopea", exact=True).click()
    page.get_by_text("Revisar PNG", exact=True).click(timeout=45000 if live else 6000)
    page.get_by_text("Aprovar cópia na galeria", exact=True).wait_for(timeout=15000)
    assert page.evaluate("localStorage.getItem('openflow_assets')") == None
    page.get_by_text("Aprovar cópia na galeria", exact=True).click()
    page.get_by_text("Cópia aprovada", exact=True).filter(visible=True).first.wait_for()
    copy = json.loads(page.evaluate("localStorage.getItem('openflow_assets')"))[0]
    assert copy["model"] == "Photopea" and copy["url"].startswith(
        "data:image/png;base64,"
    )
    assert image.read_bytes() == original
    page.get_by_label("Importar para Photopea").set_input_files(str(image))
    page.get_by_label("Revisar PNG exportado").set_input_files(str(image))
    assert page.locator("iframe[title='Editor Photopea']").count() == 0
    page.get_by_text("Aprovar cópia na galeria", exact=True).click()
    assert (
        len(json.loads(page.evaluate("localStorage.getItem('openflow_assets')"))) == 2
    )
    print("PASS Photopea", "real" if live else "simulado")
    b.close()
    server.shutdown()
