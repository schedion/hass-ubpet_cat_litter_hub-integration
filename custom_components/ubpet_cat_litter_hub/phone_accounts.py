"""Login variants for accounts registered with a phone number.

E-mail accounts are sent exactly as configured. Phone accounts may additionally need the
international dialing code as ``areaCode`` (``86`` instead of ``CN``) and the number without
that prefix, which is how the mainland China app signs in. The configured form always comes first.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

_DIALING_CODES: dict[str, str] = json.loads(
    Path(__file__).with_name("dialing_codes.json").read_text(encoding="utf-8")
)
_SEPARATORS = re.compile(r"[\s\-().]")
_PHONE_NUMBER = re.compile(r"\+?[0-9]{5,15}")


def is_phone_account(account: str) -> bool:
    return bool(_PHONE_NUMBER.fullmatch(_SEPARATORS.sub("", account)))


def dialing_code(area_code: str) -> str | None:
    """Accept either an ISO country (``CN``) or an already numeric dialing code (``86``)."""
    if area_code.isdigit():
        return area_code
    return _DIALING_CODES.get(area_code.upper())


def local_number(account: str, code: str) -> str:
    """Strip separators and a typed ``+86`` / ``0086`` prefix that matches the dialing code."""
    digits = _SEPARATORS.sub("", account)
    for prefix in ("+" + code, "00" + code):
        if digits.startswith(prefix):
            return digits[len(prefix):]
    return digits.lstrip("+")


def login_variants(account: str, area_code: str) -> list[tuple[str, str]]:
    """Return the ``(account, areaCode)`` pairs to try, without duplicates."""
    variants = [(account, area_code)]
    code = dialing_code(area_code) if is_phone_account(account) else None
    if code:
        variants.append((local_number(account, code), code))
    return list(dict.fromkeys(variants))
