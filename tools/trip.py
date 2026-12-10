#!/usr/bin/env python3
"""Cifra e decifra i file di viaggio dell'app.

  python3 tools/trip.py encrypt private/barcellona.json trips/barcellona.enc.json
  python3 tools/trip.py decrypt trips/barcellona.enc.json private/barcellona.json

Il token si legge da private/token.txt oppure dalla variabile TRIP_TOKEN.
La cartella private/ è in .gitignore: il testo in chiaro non va mai committato.
Formato del file cifrato: {"v":1,"kdf":"PBKDF2-SHA256","it":N,"salt","iv","ct"} in base64;
ct è AES-GCM (testo cifrato + tag), come lo legge crypto.subtle nel browser.
Richiede: pip install cryptography
"""
import base64, json, os, sys
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

ITERATIONS = 310000
HERE = os.path.dirname(os.path.abspath(__file__))
TOKEN_FILE = os.path.join(HERE, "..", "private", "token.txt")


def token():
    t = os.environ.get("TRIP_TOKEN") or (open(TOKEN_FILE).read().strip() if os.path.exists(TOKEN_FILE) else "")
    if not t:
        sys.exit("Token mancante: mettilo in private/token.txt o in TRIP_TOKEN.")
    return t


def key(tok, salt, it):
    return PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=it).derive(tok.encode())


def encrypt(src, dst):
    data = json.load(open(src, encoding="utf-8"))
    salt, iv = os.urandom(16), os.urandom(12)
    ct = AESGCM(key(token(), salt, ITERATIONS)).encrypt(iv, json.dumps(data, ensure_ascii=False, separators=(",", ":")).encode(), None)
    b = lambda x: base64.b64encode(x).decode()
    json.dump({"v": 1, "kdf": "PBKDF2-SHA256", "it": ITERATIONS, "salt": b(salt), "iv": b(iv), "ct": b(ct)}, open(dst, "w"))
    print("cifrato", src, "->", dst)


def decrypt(src, dst):
    box = json.load(open(src))
    d = lambda k: base64.b64decode(box[k])
    plain = AESGCM(key(token(), d("salt"), box["it"])).decrypt(d("iv"), d("ct"), None)
    json.dump(json.loads(plain), open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("decifrato", src, "->", dst)


if __name__ == "__main__":
    if len(sys.argv) != 4 or sys.argv[1] not in ("encrypt", "decrypt"):
        sys.exit(__doc__)
    (encrypt if sys.argv[1] == "encrypt" else decrypt)(sys.argv[2], sys.argv[3])
