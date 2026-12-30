import requests
import time
from weather import find_city, fetch


class FakeResponse:
    def __init__(self, status_code, result):
        self.status_code = status_code
        self.result = result

    def json(self):
        return self.result


def test_find_city(monkeypatch):
    fake = FakeResponse(200, {"results": [{"latitude": 1.5, "longitude": 2.5}]})
    monkeypatch.setattr(requests, "get", lambda url, params, timeout: fake)
    assert find_city("any_city") == (1.5, 2.5)


def test_findcity_request_fail_test(monkeypatch):
    fake = FakeResponse(404, {})
    monkeypatch.setattr(requests, "get", lambda url, params, timeout: fake)
    assert find_city("test_city") is None


def test_find_city_notfound(monkeypatch):
    fake = FakeResponse(200, {})
    monkeypatch.setattr(requests, "get", lambda url, params, timeout: fake)
    assert find_city("any_city") is None


def test_fetch_retries_after_timeout(monkeypatch):
    calls = []

    def fake_get(url, params, timeout):
        calls.append(url)
        if len(calls) == 1:
            raise requests.exceptions.Timeout
        return FakeResponse(200, {"ok": True})

    monkeypatch.setattr(requests, "get", fake_get)
    monkeypatch.setattr(time, "sleep", lambda seconds: None)

    assert fetch("any url", {}) == {"ok": True}


def test_fetch_gives_up(monkeypatch):
    calls = []

    def fake_get(url, params, timeout):
        calls.append(url)
        raise requests.exceptions.Timeout

    monkeypatch.setattr(requests, "get", fake_get)
    monkeypatch.setattr(time, "sleep", lambda seconds: None)

    assert fetch("any url", {}) is None
    assert len(calls) == 3
