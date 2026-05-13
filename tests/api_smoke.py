from __future__ import annotations

import json
from urllib.request import Request, urlopen


def fetch_json(url: str, method: str = "GET", payload: dict | None = None) -> dict:
    data = None
    headers = {}
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"

    request = Request(url, data=data, method=method, headers=headers)
    with urlopen(request) as response:
        return json.loads(response.read().decode("utf-8"))


def main() -> None:
    health = fetch_json("http://127.0.0.1:8000/health")
    assert health["status"] == "ok"

    state = fetch_json("http://127.0.0.1:8000/api/state")
    assert state["efficiency_score"] > 0
    assert len(state["channels"]) >= 8

    command = fetch_json(
        "http://127.0.0.1:8000/api/command",
        method="POST",
        payload={"text": "increase Snap budget by 15% for the next 4 hours because we have a flash sale"},
    )
    assert command["action"] == "increase"
    assert command["channel"] == "snap"


if __name__ == "__main__":
    main()
