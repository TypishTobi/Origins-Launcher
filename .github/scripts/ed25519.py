"""Ed25519 (RFC 8032) in reinem Python – für die Signatur des Mod-Paket-Manifests.

Nur Prüfen läuft im Launcher; Signieren nutzt das Pack-Werkzeug. Langsam (einige ms), aber ohne native Abhängigkeit.
Zeitkonstanz ist beim Prüfen öffentlicher Daten unnötig; der private Schlüssel wird nur im Pack-Werkzeug benutzt.
"""
from __future__ import annotations

import hashlib

_p = 2 ** 255 - 19
_L = 2 ** 252 + 27742317777372353535851937790883648493
_d = (-121665 * pow(121666, _p - 2, _p)) % _p
_I = pow(2, (_p - 1) // 4, _p)


def _inv(x: int) -> int:
    return pow(x, _p - 2, _p)


def _xrecover(y: int) -> int:
    xx = (y * y - 1) * _inv(_d * y * y + 1)
    x = pow(xx, (_p + 3) // 8, _p)
    if (x * x - xx) % _p != 0:
        x = (x * _I) % _p
    if (x * x - xx) % _p != 0:
        raise ValueError("kein Punkt der Kurve")
    if x & 1:
        x = _p - x
    return x


_By = (4 * _inv(5)) % _p
_B = (_xrecover(_By), _By, 1, (_xrecover(_By) * _By) % _p)   # erweiterte Koordinaten (X, Y, Z, T)
_ZERO = (0, 1, 1, 0)


def _add(P, Q):
    x1, y1, z1, t1 = P
    x2, y2, z2, t2 = Q
    a = (y1 - x1) * (y2 - x2) % _p
    b = (y1 + x1) * (y2 + x2) % _p
    c = t1 * 2 * _d * t2 % _p
    dd = z1 * 2 * z2 % _p
    e, f, g, h = b - a, dd - c, dd + c, b + a
    return (e * f % _p, g * h % _p, f * g % _p, e * h % _p)


def _mul(s: int, P):
    Q = _ZERO
    while s > 0:
        if s & 1:
            Q = _add(Q, P)
        P = _add(P, P)
        s >>= 1
    return Q


def _equal(P, Q) -> bool:
    x1, y1, z1, _ = P
    x2, y2, z2, _ = Q
    return (x1 * z2 - x2 * z1) % _p == 0 and (y1 * z2 - y2 * z1) % _p == 0


def _encode(P) -> bytes:
    x, y, z, _ = P
    zi = _inv(z)
    x, y = x * zi % _p, y * zi % _p
    return int.to_bytes(y | ((x & 1) << 255), 32, "little")


def _decode(s: bytes):
    if len(s) != 32:
        raise ValueError("Punkt muss 32 Bytes haben")
    y = int.from_bytes(s, "little")
    sign = y >> 255
    y &= (1 << 255) - 1
    if y >= _p:
        raise ValueError("ungültiger Punkt")
    x = _xrecover(y)
    if x == 0 and sign:
        raise ValueError("ungültiger Punkt")
    if (x & 1) != sign:
        x = _p - x
    return (x, y, 1, x * y % _p)


def _h(data: bytes) -> int:
    return int.from_bytes(hashlib.sha512(data).digest(), "little")


def _secret_scalar(seed: bytes) -> tuple[int, bytes]:
    h = hashlib.sha512(seed).digest()
    a = int.from_bytes(h[:32], "little")
    a &= (1 << 254) - 8
    a |= 1 << 254
    return a, h[32:]


def public_key(seed: bytes) -> bytes:
    if len(seed) != 32:
        raise ValueError("privater Schlüssel muss 32 Bytes haben")
    a, _ = _secret_scalar(seed)
    return _encode(_mul(a, _B))


def sign(seed: bytes, msg: bytes) -> bytes:
    a, prefix = _secret_scalar(seed)
    A = _encode(_mul(a, _B))
    r = _h(prefix + msg) % _L
    R = _encode(_mul(r, _B))
    k = _h(R + A + msg) % _L
    S = (r + k * a) % _L
    return R + int.to_bytes(S, 32, "little")


def verify(public: bytes, msg: bytes, signature: bytes) -> bool:
    """True, wenn signature eine gültige Ed25519-Signatur von msg unter public ist."""
    try:
        if len(public) != 32 or len(signature) != 64:
            return False
        A = _decode(public)
        R = _decode(signature[:32])
        S = int.from_bytes(signature[32:], "little")
        if S >= _L:
            return False
        k = _h(signature[:32] + public + msg) % _L
        return _equal(_mul(S, _B), _add(R, _mul(k, A)))
    except ValueError:
        return False
