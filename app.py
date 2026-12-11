from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs
import os

# Get the directory where app.py is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class CalculatorServer(BaseHTTPRequestHandler):

    def show_page(self, result="0"):

        html_path = os.path.join(BASE_DIR, "index.html")

        with open(html_path, encoding="utf-8") as file:
            html = file.read()

        html = html.replace("{{result}}", str(result))

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()

        self.wfile.write(html.encode("utf-8"))

    def do_GET(self):

        if self.path == "/style.css":

            css_path = os.path.join(BASE_DIR, "style.css")

            with open(css_path, "rb") as file:
                css = file.read()

            self.send_response(200)
            self.send_header("Content-Type", "text/css")
            self.end_headers()

            self.wfile.write(css)

        elif self.path == "/":
            self.show_page()

        else:
            self.send_error(404)

    def do_POST(self):

        length = int(self.headers["Content-Length"])

        data = self.rfile.read(length).decode("utf-8")

        form = parse_qs(data)