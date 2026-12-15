"""Vercel serverless entrypoint for /api/status.

All request handling lives in server.Handler so local and Vercel deployments
share exactly the same code (including the HTTP Basic Auth gate).
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from server import Handler


class handler(Handler):
    pass
