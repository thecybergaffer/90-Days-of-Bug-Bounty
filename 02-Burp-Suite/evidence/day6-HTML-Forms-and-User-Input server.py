#!/usr/bin/env python3
"""Day 06 reconstructed local registration server.

Run with: python3 server.py
Open: http://127.0.0.1:8000/register

This is a teaching example, not a production registration system.
It demonstrates that hidden form values are client-controlled.
Passwords are never printed or stored.
"""
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs

HOST = "127.0.0.1"
PORT = 8000


class RegistrationHandler(BaseHTTPRequestHandler):
    def send_html(self, status, body):
        data = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path != "/register":
            self.send_html(404, "<h1>404 - Page not found</h1>")
            return
        try:
            with open("registration.html", encoding="utf-8") as page:
                self.send_html(200, page.read())
        except FileNotFoundError:
            self.send_html(500, "<h1>registration.html was not found</h1>")

    def do_POST(self):
        if self.path != "/register":
            self.send_html(404, "<h1>404 - Page not found</h1>")
            return

        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length).decode("utf-8")
        form = parse_qs(raw)

        username = form.get("username", [""])[0].strip()
        email = form.get("email", [""])[0].strip()
        submitted_role = form.get("role", [""])[0].strip()

        # Do not log or store the submitted password.
        if not username or not email:
            print("Registration rejected: username or email missing.")
            self.send_html(400, "<h1>400 - Username and email are required</h1>")
            return

        # This is only the value received from the browser.
        # It must never be used to grant privileges.
        print("Registration request received.")
        print(f"Username: {username}")
        print(f"Email: {email}")
        print(f"Submitted role value: {submitted_role}")
        print("Password: [not logged]")

        self.send_html(
            200,
            "<h1>Registration request received</h1>"
            "<p>Check the terminal for the safe request summary.</p>"
        )


if __name__ == "__main__":
    print(f"Starting server at http://{HOST}:{PORT}")
    print("Open http://127.0.0.1:8000/register in Chromium.")
    HTTPServer((HOST, PORT), RegistrationHandler).serve_forever()
