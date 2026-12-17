"""First login of a new or changed account, independent of Home Assistant.

Regional app variants keep their accounts under their own app ID on the same server. When the
selected app profile gets an unambiguous "no such account" or "app not accepted" answer, the other
known app profiles of that server are tried. Any password rejection stops the search at once, so
no extra failed password attempts are produced. Other servers are never tried automatically.
"""

from __future__ import annotations

from .api import UbpetClient
from .cloud_http import UbpetAccountNotFoundError, UbpetAppRejectedError

# Entry fields handed to the REST client; mirrors const.CLIENT_KEYS plus the area code.
_CLIENT_FIELDS = ("account", "password", "app_key", "device_id", "base_url", "app_id", "product", "area_code")
_UNKNOWN_TO_THIS_APP = (UbpetAccountNotFoundError, UbpetAppRejectedError)


def connect(data: dict, alternative_apps: list[dict] | tuple = ()) -> tuple[dict, list]:
    """Log in and list the boxes.

    Returns the entry data that worked, including the account and area code the server accepted,
    and the device list. Raises the answer of the selected app profile if no profile knows the account.
    """
    first_failure = None
    for candidate in (data, *({**data, **app} for app in alternative_apps)):
        client = UbpetClient(**{key: candidate[key] for key in _CLIENT_FIELDS})
        try:
            client.login()
        except _UNKNOWN_TO_THIS_APP as failure:
            first_failure = first_failure or failure
            continue
        accepted = {**candidate, "account": client.account, "area_code": client.area_code}
        return accepted, client.get_devices()
    raise first_failure
