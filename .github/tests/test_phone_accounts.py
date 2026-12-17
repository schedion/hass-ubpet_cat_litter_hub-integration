"""Phone accounts get a dialing-code variant; e-mail accounts are sent unchanged."""

import pytest
from test_history import load

phone = load("phone_accounts")


@pytest.mark.parametrize(("account", "area", "expected"), [
    ("owner@example.test", "DE", [("owner@example.test", "DE")]),
    ("13800138000", "CN", [("13800138000", "CN"), ("13800138000", "86")]),
    ("+86 138 0013 8000", "CN", [("+86 138 0013 8000", "CN"), ("13800138000", "86")]),
    ("0086-13800138000", "CN", [("0086-13800138000", "CN"), ("13800138000", "86")]),
    ("13800138000", "86", [("13800138000", "86")]),
    ("0912345678", "TW", [("0912345678", "TW"), ("0912345678", "886")]),
    ("12345678", "ZZ", [("12345678", "ZZ")]),
])
def test_login_variants(account, area, expected):
    assert phone.login_variants(account, area) == expected
