import ipaddress
import re
import socket
from urllib.parse import urlsplit

URL_KEY = re.compile(r"(^|[_-])(url|URL|endpoint|webhook)$|[a-z0-9](Url|URL|Endpoint|Webhook)$")
HOST_KEY = re.compile(r"^(host|server|hostname)$")
ADDRESS_KEYS = ("url", "endpoint", "host", "server", "hostname")
LOCAL_NAMES = (".localhost", ".local", ".internal", ".home.arpa", ".lan")
NUMERIC_HOST = re.compile(r"^[0-9a-fx.]+$", re.IGNORECASE)
RESOLVE_SECONDS = 3.0


class UnsafeAddress(ValueError):
    pass


def _private(ip: ipaddress._BaseAddress) -> bool:
    mapped = getattr(ip, "ipv4_mapped", None)
    if mapped is not None:
        ip = mapped
    return not ip.is_global or ip.is_multicast


def _addresses(host: str) -> list[ipaddress._BaseAddress]:
    try:
        return [ipaddress.ip_address(host)]
    except ValueError:
        pass
    if NUMERIC_HOST.match(host):
        raise UnsafeAddress(f"{host} is a numeric address formlit does not take from agents; write it as a dotted address or a name")
    old = socket.getdefaulttimeout()
    socket.setdefaulttimeout(RESOLVE_SECONDS)
    try:
        found = socket.getaddrinfo(host, None)
    except OSError as exc:
        raise UnsafeAddress(f"{host} does not resolve ({exc})") from exc
    finally:
        socket.setdefaulttimeout(old)
    return [ipaddress.ip_address(str(row[4][0]).split("%")[0]) for row in found]


def check_host(host: str) -> None:
    name = host.strip("[]").lower().rstrip(".")
    if not name or name == "localhost" or name.endswith(LOCAL_NAMES):
        raise UnsafeAddress(f"{host or 'an empty host'} is this computer or a private network; agents may only use public hosts")
    if any(_private(ip) for ip in _addresses(name)):
        raise UnsafeAddress(f"{host} is this computer, a private network or a link-local address; agents may only use public hosts")


def check_url(value: str) -> None:
    parts = urlsplit(value)
    if parts.scheme not in ("http", "https") or not parts.hostname:
        raise UnsafeAddress(f"{value!r} must be an http or https address")
    if "@" in parts.netloc:
        raise UnsafeAddress("a service address must not carry a user name or password; use the service's own fields")
    check_host(parts.hostname)


def host_of(settings: dict) -> str:
    for key in ADDRESS_KEYS:
        value = settings.get(key) if isinstance(settings, dict) else None
        if isinstance(value, str) and value.strip():
            text = value.strip()
            parts = urlsplit(text if "://" in text else f"//{text}")
            try:
                port = parts.port
            except ValueError:
                port = None
            return f"{(parts.hostname or '').lower()}{':' + str(port) if port else ''}"
    return ""
