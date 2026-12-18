FRAME_ANCESTORS = ("'self'", "http://127.0.0.1:*", "http://localhost:*", "tauri://localhost", "http://tauri.localhost", "https://tauri.localhost")
POLICY = ("frame-ancestors " + " ".join(FRAME_ANCESTORS)).encode("latin-1")
CSP = b"content-security-policy"


def framed_page(scope, headers: dict[str, str]) -> bool:
    path = str(scope.get("path", ""))
    return (scope.get("type") == "http" and scope.get("method") in ("GET", "HEAD")
            and headers.get("sec-fetch-dest", "").strip().lower() == "iframe"
            and headers.get("sec-fetch-mode", "").strip().lower() == "navigate"
            and not path.startswith(("/api/", "/mcp")))


class FrameGuard:
    def __init__(self, app) -> None:
        self.app = app

    async def __call__(self, scope, receive, send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        async def stamped(message) -> None:
            if message["type"] == "http.response.start":
                headers = list(message.get("headers", []))
                if not any(k.lower() == CSP for k, _ in headers):
                    message = {**message, "headers": [*headers, (CSP, POLICY)]}
            await send(message)

        await self.app(scope, receive, stamped)
