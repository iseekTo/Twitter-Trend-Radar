"""Vercel serverless entrypoint that serves the radar UI.

A vercel.json rewrite sends "/" (and "/index.html") here. The HTML is written
to the response by server.Handler, behind the same HTTP Basic Auth gate as
the API routes, so the UI cannot be viewed without the password either.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from server import Handler


class handler(Handler):
    def do_GET(self):
        # The rewrite changed the URL to /api/page; treat it as the homepage.
        self.path = "/"
        super().do_GET()
