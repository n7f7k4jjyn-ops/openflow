"""Exercise the compiled timeline in Chromium, with synthetic local inputs."""

import functools, http.server, threading, subprocess, tempfile, json
from pathlib import Path
from playwright.sync_api import sync_playwright


def ff(*args):
    subprocess.run(["ffmpeg", "-v", "error", "-xerror", *args], check=True)


with tempfile.TemporaryDirectory() as tmp, sync_playwright() as p:
    root = Path(tmp)
    src = root / "source.mp4"
    ff(
        "-f",
        "lavfi",
        "-i",
        "testsrc2=s=320x180:d=2:r=24",
        "-f",
        "lavfi",
        "-i",
        "sine=d=2",
        "-c:v",
        "libx264",
        "-c:a",
        "aac",
        str(src),
    )
    server = http.server.ThreadingHTTPServer(
        ("127.0.0.1", 0),
        functools.partial(
            http.server.SimpleHTTPRequestHandler,
            directory=Path(__file__).parent / "dist",
        ),
    )
    threading.Thread(target=server.serve_forever, daemon=True).start()
    origin = "http://127.0.0.1:" + str(server.server_port)

    def new_session():
        b = p.chromium.launch(executable_path="/usr/bin/chromium")
        page = b.new_page(viewport={"width": 1600, "height": 940})
        page.set_default_timeout(6000)
        page.on("pageerror", lambda e: print("PAGE", e))
        page.on("console", lambda m: print(m.text[:160]) if m.type == "error" else None)
        page.route(
            "**/*",
            lambda r: (
                r.continue_() if r.request.url.startswith(origin + "/") else r.abort()
            ),
        )
        page.goto(origin)
        page.get_by_text("Get started", exact=True).first.click()
        page.get_by_text("Skip", exact=True).click()
        page.get_by_text("New Project", exact=True).first.click()
        page.get_by_role("button", name="Timeline").first.click()
        return b, page

    b, page = new_session()
    page.locator('input[type=file][accept^="video/"]').set_input_files(str(src))
    page.get_by_text("source.mp4", exact=True).first.click()
    page.get_by_label("Duration:").fill("1")
    page.get_by_label("Corte (s)").fill("0.3")
    page.get_by_label("Dissolver").check()
    page.get_by_label("P&B").check()
    still = root / "red.png"
    ff("-f", "lavfi", "-i", "color=c=red:s=320x180", "-frames:v", "1", str(still))
    audio = root / "track.wav"
    ff("-f", "lavfi", "-i", "sine=frequency=880:d=1.5", str(audio))
    for file, start, length in [(still, "0.5", "1"), (audio, "0", "1.5")]:
        page.locator('input[type=file][accept^="video/"]').set_input_files(str(file))
        page.get_by_text(file.name, exact=True).first.click()
        page.get_by_label("Start:").fill(start)
        page.get_by_label("Duration:").fill(length)
        if file == still:
            page.get_by_label("Dissolver").check()
    page.get_by_text("Add Caption", exact=False).first.click()
    page.get_by_text("New Caption", exact=True).click()
    page.get_by_label("Duration:").fill("1")
    page.get_by_placeholder("Caption text...").fill("Estúdio 3.1")
    page.get_by_role("button", name="assets", exact=True).click()
    page.get_by_role("button", name="Timeline").first.click()
    assert page.get_by_text("source.mp4", exact=True).count() == 1
    page.get_by_label("Formato MP4").select_option("9:16")
    project = root / "edit.cfs31"
    with page.expect_download() as saved:
        page.get_by_text("Salvar timeline", exact=True).click()
    saved.value.save_as(project)
    b.close()
    raw = project.read_bytes()
    assert b"blob:" not in raw and raw.startswith(b"CFS31TL1")
    b, page = new_session()
    field = page.locator('input[accept=".cfs31"]')
    field.set_input_files(str(project))
    page.get_by_text("Timeline recuperada com 4 clipes.", exact=True).wait_for()
    assert page.get_by_label("Formato MP4").input_value() == "9:16"
    page.get_by_label("Selecionar clipe").select_option(index=1)
    assert page.get_by_label("Corte (s)").input_value() == "0.3"
    assert page.get_by_label("P&B").is_checked()
    assert page.get_by_label("Dissolver").is_checked()
    page.get_by_label("Selecionar clipe").select_option(index=4)
    assert page.get_by_placeholder("Caption text...").input_value() == "Estúdio 3.1"
    corrupt = root / "broken.cfs31"
    corrupt.write_bytes(raw[:-1] + bytes([raw[-1] ^ 1]))
    field.set_input_files(str(corrupt))
    page.get_by_text(
        "Arquivo de timeline inválido ou incompleto.", exact=True
    ).wait_for()
    assert page.get_by_text("source.mp4", exact=True).count() == 1
    print("PASS reopened after browser restart, rejected damaged media")
    for fmt, dims in [("16:9", (1280, 720)), ("9:16", (720, 1280))]:
        page.get_by_label("Formato MP4").select_option(fmt)
        page.get_by_text("Exportar MP4", exact=True).click()
        page.locator('a[download="studio.mp4"],p[role=alert]').first.wait_for(
            timeout=65000
        )
        assert not page.locator("p[role=alert]").count(), page.locator(
            "p[role=alert]"
        ).first.inner_text()
        with page.expect_download() as download:
            page.get_by_text("Baixar MP4", exact=True).click()
        video = root / (str(dims[0]) + ".mp4")
        download.value.save_as(video)
        ff("-i", str(video), "-f", "null", "-")
        info = json.loads(
            subprocess.check_output(
                ["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(video)]
            )
        )
        v, a = info["streams"]
        assert (
            (v["width"], v["height"]) == dims
            and v["codec_name"] == "h264"
            and a["codec_name"] == "aac"
            and int(v["nb_frames"]) == 36
        )
        # Prove the still is actually visible after the dissolve, not a black tail.
        rgb = subprocess.check_output(
            [
                "ffmpeg",
                "-v",
                "error",
                "-ss",
                "1.25",
                "-i",
                str(video),
                "-frames:v",
                "1",
                "-vf",
                "crop=10:10:(iw-10)/2:(ih-10)/2,scale=1:1",
                "-f",
                "rawvideo",
                "-pix_fmt",
                "rgb24",
                "-",
            ]
        )
        assert rgb[0] > 200 and max(rgb[1:]) < 35, rgb
        print("PASS", fmt, video.stat().st_size, list(rgb))
    b.close()
    server.shutdown()
