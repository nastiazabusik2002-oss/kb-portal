"""Статичний сервер Довідника: той самий http.server, але з «Cache-Control: no-cache».
Без цього браузери днями показували стару збережену сторінку (і нові посилання на статті не відкривались).
no-cache не забороняє кеш — браузер просто щоразу перевіряє версію (відповідь 304, якщо нічого не змінилось)."""
import sys
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer


class Handler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-cache")
        self.send_header("X-Content-Type-Options", "nosniff")
        super().end_headers()


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8080
    ThreadingHTTPServer(("0.0.0.0", port), partial(Handler, directory="/app")).serve_forever()
