"""Download provider media without credentials and reject truncated containers."""
import ipaddress
import socket
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, build_opener
from http.client import HTTPException


class Problem(Exception):
    """A message safe to display without secrets or signed URLs."""


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def check_url(url):
    try:
        parsed=urlsplit(url)
        if (parsed.scheme!="https" or not parsed.hostname or parsed.username is not None
                or parsed.port not in (None,443) or any(c.isspace() for c in url)):
            raise Problem("Expected an HTTPS video URL without credentials")
        rows=socket.getaddrinfo(parsed.hostname,443,type=socket.SOCK_STREAM)
        addresses=[ipaddress.ip_address(r[4][0]) for r in rows]
        if not addresses or any(not a.is_global or a.is_multicast for a in addresses):
            raise Problem("Expected a public video host")
    except (OSError,ValueError,UnicodeError):
        raise Problem("Could not validate the video host. Resume later.") from None


class MediaRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        check_url(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def check_mp4(file):
    """Check complete top-level boxes, including extended-size boxes."""
    total = file.tell()
    offset, found = 0, set()
    while offset + 8 <= total:
        file.seek(offset)
        size = int.from_bytes(file.read(4), "big")
        kind = file.read(4)
        header = 8
        if size == 1:
            size = int.from_bytes(file.read(8), "big")
            header = 16
        elif size == 0:
            size = total - offset
        if size < header or offset + size > total:
            break
        if size > header:
            found.add(kind)
        offset += size
    if offset != total or not {b"ftyp", b"moov", b"mdat"} <= found:
        raise Problem("视频不是完整的 MP4，请用 --resume 重新下载。")


def _download(url, file):
    check_url(url)
    # The CDN request is separate and anonymous, even after a redirect.
    with build_opener(MediaRedirect).open(url, timeout=60) as response:
        if response.status != 200:
            raise Problem("未收到完整视频，请用 --resume 重新下载。")
        while chunk := response.read(256 * 1024):
            if file.tell()+len(chunk)>512*1024**2: raise Problem("Video exceeds 512 MiB")
            file.write(chunk)
        expected = response.headers.get("Content-Length")
        if expected is not None and file.tell() != int(expected):
            raise Problem("下载长度不符，请用 --resume 重新下载。")
    check_mp4(file)


def download(url, file):
    try:
        _download(url,file)
    except (ValueError,OSError,HTTPException):
        raise Problem("Unable to download the full video. Check the provider and resume by task ID.") from None
