# -*- coding: utf-8 -*-
"""极简 Mock 服务：按配置返回响应，并记录请求"""
import json
import os
import time

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

HERE = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(HERE, "mocks", "routes.json")

app = FastAPI(title="Simple Mock Server")
requests_log = []


def load_config():
    with open(CONFIG_PATH, encoding="utf-8") as f:
        return json.load(f)


@app.api_route("/{path:path}", methods=["GET", "POST", "PUT", "DELETE"])
async def mock(path: str, request: Request):
    full = "/" + path
    body = await request.body()
    requests_log.append({
        "path": full,
        "method": request.method,
        "body": body.decode("utf-8", errors="ignore")[:500],
        "time": time.strftime("%H:%M:%S"),
    })

    config = load_config()
    rule = config.get(full)
    if not rule:
        return JSONResponse(status_code=404, content={"error": "no mock rule for " + full})

    delay = rule.get("delay", 0)
    if delay:
        time.sleep(delay)

    return JSONResponse(status_code=rule.get("status", 200), content=rule.get("body", {}))


@app.get("/__requests")
def list_requests():
    """查看收到的请求，用于核对参数"""
    return {"count": len(requests_log), "items": requests_log[-50:]}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=9000)
