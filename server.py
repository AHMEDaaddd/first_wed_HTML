from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse
from pathlib import Path

# Папка с HTML-файлами
TEMPLATES_DIR = Path(__file__).parent / "templates"

# Маршруты -> файлы
ROUTES = {
    "/": TEMPLATES_DIR / "index.html",
    "/catalog": TEMPLATES_DIR / "catalog.html",
    "/category": TEMPLATES_DIR / "category.html",
    "/contacts": TEMPLATES_DIR / "contacts.html",
}

class App(BaseHTTPRequestHandler):
    def _send_html_file(self, file_path: Path, status: int = 200) -> None:
        """Читает HTML через open() и отдаёт как text/html (требование задания)."""
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()
            self.send_response(status)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(content.encode("utf-8"))
        except FileNotFoundError:
            self.send_error(404, "File not found")

    def do_GET(self) -> None:  # noqa: N802 (сигнатура из BaseHTTPRequestHandler)
        path = urlparse(self.path).path
        # Если путь неизвестен — показываем контакты (соответствует духу задания)
        file_path = ROUTES.get(path, ROUTES["/contacts"])
        self._send_html_file(file_path)

    def do_POST(self) -> None:  # noqa: N802
        # Обрабатываем отправку формы только на /contact
        if urlparse(self.path).path != "/contact":
            self.send_error(404, "Unsupported POST path")
            return

        length = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(length).decode("utf-8")
        data = parse_qs(raw)

        name = data.get("name", [""])[0]
        email = data.get("email", [""])[0]
        message = data.get("message", [""])[0]

        print("=== NEW CONTACT FORM SUBMISSION ===")
        print(f"Name   : {name}")
        print(f"Email  : {email}")
        print(f"Message: {message}")
        print("===================================")

        # После POST рендерим страницу «Контакты» снова
        self._send_html_file(ROUTES["/contacts"])

def run(host: str = "127.0.0.1", port: int = 8000) -> None:
    with HTTPServer((host, port), App) as httpd:
        print(f"Server runs on http://{host}:{port}")
        httpd.serve_forever()

if __name__ == "__main__":
    run()