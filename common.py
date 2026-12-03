"""
Common initialization for CoolProp py4web application
This replaces web2py's models/db.py and models/menu.py
"""
import os
from py4web import Session, Flash
from py4web.utils.auth import Auth
from pydal.validators import *
from .models import db

# Create databases folder if it doesn't exist
os.makedirs(os.path.join(os.path.dirname(__file__), "databases"), exist_ok=True)

# Session configuration.  The secret signs session cookies (including auth
# logins), so it must not live in this public repo.  Set it in the
# environment; on PythonAnywhere, set os.environ in the WSGI file before the
# app is imported.  There is deliberately no fallback: a default secret would
# let anyone forge a session.
SESSION_SECRET_ENV = "COOLPROP_SESSION_SECRET"
# Placeholders that have appeared in this public repo's code or docs.
_PUBLIC_PLACEHOLDERS = {
    "change-this-to-a-secret-key",
    "your-very-long-random-secret-key-here",
    "PASTE-THE-GENERATED-KEY-HERE",
}
_session_secret = os.environ.get(SESSION_SECRET_ENV, "").strip()
if len(_session_secret) < 32 or _session_secret in _PUBLIC_PLACEHOLDERS:
    raise RuntimeError(
        f"Environment variable {SESSION_SECRET_ENV} must be set to a random "
        "string of at least 32 characters.  Generate one with: "
        'python3 -c "import secrets; print(secrets.token_hex(32))"'
    )
session = Session(secret=_session_secret)

# Flash messages for passing messages between page loads
flash = Flash()

# Auth configuration
auth = Auth(session, db, define_tables=True)

# Configure auth settings
auth.param.registration_requires_confirmation = False
auth.param.registration_requires_approval = False
auth.param.login_after_registration = True

# This will be used by controllers
T = lambda s: s  # Simple translation function, can be enhanced later
