"""Prüft pack/pack.json und signiert es mit dem Secret PACK_SIGNING_KEY (läuft nur in GitHub Actions).

Signiert wird nur ein Paket, das formal stimmt (Format, HTTPS-Quellen, Prüfsummen) und dessen Revision höher ist als
die des vorherigen Commits. Die Signatur wird gegen den öffentlichen Schlüssel geprüft, der in den Launchern steckt.
"""
from __future__ import annotations

import base64
import json
import os
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ed25519  # noqa: E402

PUBLIC_KEY = os.environ.get("PACK_PUBLIC_KEY") or "U1/5S6G7x/tHh1QrvTl8mz5TO6sJDzuwBUJpciRu1UU="
PACK = Path("pack/pack.json")
SIG = Path("pack/pack.json.sig")
HTTPS = re.compile(r"https://[A-Za-z0-9.\-]+(:\d+)?/[A-Za-z0-9._~%/+\-]*")


def fail(msg: str) -> None:
    print(f"::error::{msg}")
    sys.exit(1)


def check(m: dict) -> None:
    if not isinstance(m, dict) or m.get("format") != 1 or not isinstance(m.get("revision"), int):
        fail("Format/Revision fehlt")
    if not isinstance(m.get("mods"), list) or not m["mods"]:
        fail("Keine Mods im Paket")
    for e in m["mods"]:
        url = str(e.get("url", ""))
        if not (HTTPS.fullmatch(url) or url == "bundled:" + str(e.get("file"))):
            fail(f"Quelle muss HTTPS sein: {e.get('id')} → {url}")
        if not re.fullmatch(r"[0-9a-f]{128}", str(e.get("sha512", ""))) or not isinstance(e.get("size"), int):
            fail(f"Prüfsumme/Größe fehlt: {e.get('id')}")
    launcher = m.get("launcher")
    if launcher is not None and not HTTPS.fullmatch(str(launcher.get("url", ""))):
        fail("launcher.url muss HTTPS sein")


def previous_revision() -> int | None:
    before = os.environ.get("BEFORE", "")
    if not before or set(before) == {"0"}:
        return None
    r = subprocess.run(["git", "show", f"{before}:{PACK}"], capture_output=True)
    if r.returncode != 0:
        return None
    try:
        return json.loads(r.stdout)["revision"]
    except (ValueError, KeyError):
        return None


def main() -> None:
    body = PACK.read_bytes()
    try:
        m = json.loads(body)
    except ValueError as e:
        fail(f"pack.json ist kein gültiges JSON: {e}")
    check(m)
    prev = previous_revision()
    if prev is not None and m["revision"] <= prev:
        fail(f"Revision {m['revision']} ist nicht höher als vorher ({prev}) – Launcher würden das Paket ablehnen")
    key = os.environ.get("PACK_SIGNING_KEY", "").strip()
    if not key:
        fail("Secret PACK_SIGNING_KEY fehlt")
    seed = base64.b64decode(key)
    pub = base64.b64decode(PUBLIC_KEY)
    if len(seed) != 32 or ed25519.public_key(seed) != pub:
        fail("PACK_SIGNING_KEY passt nicht zum öffentlichen Schlüssel der Launcher")
    sig = ed25519.sign(seed, body)
    if not ed25519.verify(pub, body, sig):
        fail("Signatur ließ sich nicht prüfen")
    SIG.write_text(base64.b64encode(sig).decode() + "\n", encoding="ascii")
    print(f"Signiert: Revision {m['revision']}, {len(m['mods'])} Mods")


if __name__ == "__main__":
    main()
