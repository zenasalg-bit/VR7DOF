"""VR7DOF minimal stateless MCP endpoint.

Deploy separately from GitHub Pages: Pages cannot execute Python.
"""
from __future__ import annotations
import json
import os
from typing import Any
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse, Response
from starlette.middleware.cors import CORSMiddleware

APP_VERSION = "0.2.0-dev"
PROTOCOL_VERSION = "2025-03-26"
SUPPORTED_PROTOCOLS = {"2024-11-05", "2025-03-26"}

app = FastAPI(title="VR7DOF MCP", version=APP_VERSION)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type", "Accept", "MCP-Protocol-Version"],
    expose_headers=["MCP-Protocol-Version"],
)

def rpc_error(request_id: Any, code: int, message: str) -> JSONResponse:
    return JSONResponse(
        {"jsonrpc": "2.0", "id": request_id, "error": {"code": code, "message": message}},
        status_code=400 if code == -32700 else 200,
        headers={"MCP-Protocol-Version": PROTOCOL_VERSION},
    )

@app.get("/")
async def root() -> dict[str, str]:
    return {"service": "VR7DOF MCP", "status": "online", "endpoint": "/mcp"}

@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok", "version": APP_VERSION}

@app.post("/mcp")
async def mcp_post(request: Request) -> Response:
    """Receive MCP JSON-RPC messages over HTTP POST."""
    try:
        raw = await request.body()
        if len(raw) > 1_000_000:
            return JSONResponse({"error": "Request body too large"}, status_code=413)
        message = json.loads(raw or b"{}")
    except (json.JSONDecodeError, UnicodeDecodeError):
        return rpc_error(None, -32700, "Parse error")

    if not isinstance(message, dict) or message.get("jsonrpc") != "2.0":
        return rpc_error(message.get("id") if isinstance(message, dict) else None,
                         -32600, "Invalid JSON-RPC request")

    method = message.get("method")
    request_id = message.get("id")
    params = message.get("params") or {}

    if method in {"notifications/initialized", "notifications/cancelled"} and request_id is None:
        return Response(status_code=202)

    if method == "initialize":
        requested = params.get("protocolVersion", PROTOCOL_VERSION)
        negotiated = requested if requested in SUPPORTED_PROTOCOLS else PROTOCOL_VERSION
        result = {
            "protocolVersion": negotiated,
            "capabilities": {"tools": {"listChanged": False}},
            "serverInfo": {"name": "VR7DOF", "version": APP_VERSION},
            "instructions": "Starter bridge only. No headset hardware is connected yet.",
        }
    elif method == "ping":
        result = {}
    elif method == "tools/list":
        result = {"tools": [
            {
                "name": "vr7dof_status",
                "description": "Check MCP bridge status. Does not read headset sensors.",
                "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
            },
            {
                "name": "vr7dof_firmware_target",
                "description": "Return declared VR7DOF firmware target metadata. This does not mean a ROM image exists or is installed.",
                "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
            },
        ]}
    elif method == "tools/call":
        tool_name = params.get("name")
        if tool_name == "vr7dof_status":
            text = "VR7DOF MCP bridge is online. No headset hardware is connected in this developer preview."
        elif tool_name == "vr7dof_firmware_target":
            text = "Target: Xiaomi Redmi 9 (codename lancelot), MediaTek Helio G80, ARM64. Firmware image: NOT BUILT. This reports target metadata only; it does not install, update, or inspect a phone."
        else:
            return rpc_error(request_id, -32602, "Unknown tool")
        result = {"content": [{"type": "text", "text": text}], "isError": False}
    else:
        return rpc_error(request_id, -32601, f"Method not found: {method}")

    if request_id is None:
        return Response(status_code=202)
    return JSONResponse(
        {"jsonrpc": "2.0", "id": request_id, "result": result},
        headers={"MCP-Protocol-Version": PROTOCOL_VERSION},
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("mcp_receiver:app", host="0.0.0.0", port=int(os.environ.get("PORT", "8000")))
