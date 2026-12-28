from http.server import BaseHTTPRequestHandler
from pathlib import Path
from urllib.parse import parse_qs, urlparse

UPLOAD_DIR = Path("/srv/uploads")


def read_upload(filename):
    return (UPLOAD_DIR / filename).read_bytes()


class DownloadHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        query = parse_qs(urlparse(self.path).query)
        filename = query.get("file", [""])[0]
        data = read_upload(filename)
        self.send_response(200)
        self.end_headers()
        self.wfile.write(data)

        
# adding a comment for testing crash recovery
