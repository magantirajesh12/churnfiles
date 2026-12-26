"""Deployment entry point: serves the Flask API and the dashboard from one process."""
import hmac
import os
from pathlib import Path

from flask import Response, request, send_from_directory

from app import app

PUBLIC = Path(__file__).resolve().parent.parent / 'public'
PASSWORD = os.environ.get('BASIC_AUTH_PASSWORD')


@app.before_request
def require_password():
    # Set BASIC_AUTH_PASSWORD to lock the whole site (the in-page demo login is not real security).
    if not PASSWORD or request.path == '/api/health':
        return None
    auth = request.authorization
    if auth and hmac.compare_digest((auth.password or '').encode(), PASSWORD.encode()):
        return None
    return Response('Login required', 401, {'WWW-Authenticate': 'Basic realm="ChurnXAI"'})


@app.get('/')
def home():
    return send_from_directory(PUBLIC, 'retention-flow.html')


@app.get('/<path:name>')
def static_files(name):
    return send_from_directory(PUBLIC, name)
