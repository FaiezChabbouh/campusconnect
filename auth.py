"""Emission et verification des JWT pour campusconnect (version durcie)."""
import os
import secrets
import time

import jwt

_ENV_SECRET = os.environ.get("JWT_SECRET_KEY", "").strip()
if len(_ENV_SECRET) < 16:
    SECRET_KEY = secrets.token_urlsafe(32)
else:
    SECRET_KEY = _ENV_SECRET

ACCESS_TOKEN_LIFETIME = 3600


def issue_token(user_id, username, role):
    payload = {
        "sub": user_id,
        "username": username,
        "role": role,
        "iat": int(time.time()),
        "exp": int(time.time()) + ACCESS_TOKEN_LIFETIME,
    }
    return jwt.encode(payload, SECRET_KEY, algorithm="HS256")


def decode_token(token):
    """Retourne le payload si le token est valide, leve une exception sinon."""
    header = jwt.get_unverified_header(token)
    if header.get("alg") != "HS256":
        raise jwt.InvalidAlgorithmError("Algorithme JWT non autorise.")
    return jwt.decode(token, SECRET_KEY, algorithms=["HS256"])


def get_token_from_header(request):
    auth_header = request.headers.get("Authorization", "")
    if auth_header.startswith("Bearer "):
        return auth_header[len("Bearer "):]
    return None
