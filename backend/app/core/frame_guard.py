FRAME_ANCESTORS = ("'self'", "http://127.0.0.1:*", "http://localhost:*", "tauri://localhost", "http://tauri.localhost", "https://tauri.localhost")
POLICY = ("frame-ancestors " + " ".join(FRAME_ANCESTORS)).encode("latin-1")
CSP = b"content-security-policy"


def framed_page(scope, headers: dict[str, str]) -> bool:
    path = str(scope.get("path", ""))
    return (scope.get("type") == "http" and scope.get("method") in ("GET", "HEAD")
            and headers.get("sec-fetch-dest", "").strip().lower() == "iframe"
            and headers.get("sec-fetch-mode", "").strip().lower() == "navigate"
            and not path.startswith(("/api/", "/mcp")))


def with_policy(headers: list[tuple[bytes, bytes]]) -> list[tuple[bytes, bytes]]:
    policies = [i for i, (k, _) in enumerate(headers) if k.lower() == CSP]
    if not policies:
        return [*headers, (CSP, POLICY)]
    if any(b"frame-ancestors" in headers[i][1].lower() for i in policies):
        return headers
    out = list(headers)
    key, value = out[policies[0]]
    out[policies[0]] = (key, value.rstrip(b"; ") + b"; " + POLICY)
    return out


class FrameGuard:
    def __init__(self, app) -> None:
        self.app = app

    async def __call__(self, scope, receive, send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        async def stamped(message) -> None:
            if message["type"] == "http.response.start":
                message = {**message, "headers": with_policy(list(message.get("headers", [])))}
            await send(message)

        await self.app(scope, receive, stamped)
