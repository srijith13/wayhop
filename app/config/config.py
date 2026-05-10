import os 
# from pydantic import BaseSettings÷
import base64
import hashlib
import hmac

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(os.path.dirname(__file__))))

SECRET_KEY = "buspass-mangaluru-2024"


def make_token(ticket_uid: str) -> str:
    return hmac.new(SECRET_KEY.encode(), ticket_uid.encode(), hashlib.sha256).hexdigest()[:20]

# from pathlib import Path
# Path(__file__).resolve().parents[2]
