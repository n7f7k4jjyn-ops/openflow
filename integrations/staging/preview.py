"""Loopback-only private preview of the same Studio. Start in isolated state directory."""

from pathlib import Path
import os
import sys

import uvicorn
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from starlette.middleware.trustedhost import TrustedHostMiddleware

ROOT = Path(__file__).resolve().parents[2]
if Path.cwd().resolve() != Path(os.environ["STUDIO_PREVIEW_STATE"]).resolve():
    raise RuntimeError("Preview requires its isolated state directory")
if os.getenv("STUDIO_JOBS") != "1":
    raise RuntimeError("Queue disabled")
sys.path.insert(0, str(ROOT / "backend"))
from main import app as api

preview = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
preview.add_middleware(TrustedHostMiddleware, allowed_hosts=["localhost", "127.0.0.1"])
preview.mount("/api", api)
preview.mount("/", StaticFiles(directory=ROOT / "web/dist", html=True))

if __name__ == "__main__":
    uvicorn.run(
        preview, host="127.0.0.1", port=18031, proxy_headers=False, access_log=False
    )
