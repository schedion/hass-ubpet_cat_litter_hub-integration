"""The first login searches the server's other app profiles only after an unambiguous answer."""

import pytest
from test_history import load

setup = load("account_setup")
http = load("cloud_http")
BASE = {"account": "owner@example.test", "password": "pw", "app_key": "selected-key", "device_id": "install",
        "base_url": "https://eu.example.test", "app_id": "selected", "product": "model", "area_code": "DE"}
ALTERNATIVES = [{"app_id": "second", "app_key": "second-key"}, {"app_id": "third", "app_key": "third-key"}]


def fake_client(monkeypatch, answers):
    """Map each app ID to the exception its login raises, or ``None`` for success."""
    tried = []

    class Client:
        def __init__(self, **connection):
            self.app_id, self.account, self.area_code = connection["app_id"], connection["account"], "86"

        def login(self):
            tried.append(self.app_id)
            if answers.get(self.app_id):
                raise answers[self.app_id]

        def get_devices(self):
            return [{"serialNumber": self.app_id}]

    monkeypatch.setattr(setup, "UbpetClient", Client)
    return tried


def test_selected_profile_is_kept_when_it_works(monkeypatch):
    tried = fake_client(monkeypatch, {})
    data, devices = setup.connect(BASE, ALTERNATIVES)
    assert tried == ["selected"] and data["app_id"] == "selected" and devices == [{"serialNumber": "selected"}]


def test_unknown_account_moves_on_to_the_next_profile(monkeypatch):
    tried = fake_client(monkeypatch, {"selected": http.UbpetAccountNotFoundError(400, {"code": 2004}),
                                      "second": http.UbpetAppRejectedError(400, {"code": 2013})})
    data, _ = setup.connect(BASE, ALTERNATIVES)
    assert tried == ["selected", "second", "third"]
    assert (data["app_id"], data["app_key"], data["area_code"]) == ("third", "third-key", "86")


def test_password_rejection_stops_the_search(monkeypatch):
    tried = fake_client(monkeypatch, {"selected": http.UbpetAccountNotFoundError(400, {"code": 2004}),
                                      "second": http.UbpetAuthenticationError(400, {"code": 2002})})
    with pytest.raises(http.UbpetAuthenticationError):
        setup.connect(BASE, ALTERNATIVES)
    assert tried == ["selected", "second"]


def test_the_selected_profile_answer_is_reported_when_nothing_matches(monkeypatch):
    first = http.UbpetAccountNotFoundError(400, {"code": 2004})
    fake_client(monkeypatch, {"selected": first, "second": http.UbpetAppRejectedError(400, {"code": 2013}),
                              "third": http.UbpetAppRejectedError(400, {"code": 2013})})
    with pytest.raises(http.UbpetAccountNotFoundError) as raised:
        setup.connect(BASE, ALTERNATIVES)
    assert raised.value is first
