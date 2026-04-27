from functools import cache

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

import tv


app = FastAPI()


@app.get("/channels")
def channels():
    html = _load_file("src/pages/remote_control.html")
    return HTMLResponse(content=html)


@app.post("/open/{channel}")
def open_channel(channel: tv.Channel):
    tv.open_channel(channel)


@cache
def _load_file(path: str):
    with open(path) as file:
        return file.read()
