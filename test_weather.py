import requests
from weather import find_city


class FakeResponse:
    def __init__(self, status_code, result, timeout):
        self.status_code = status_code
        self.result = result
        self.timeout = timeout

    def json(self):
        return self.result


def test_find_city(monkeypatch):
    fake = FakeResponse(200, {"results": [{"latitude": 1.5, "longitude": 2.5}]}, 2)
    monkeypatch.setattr(requests, "get", lambda url, params, timeout: fake)
    assert find_city("any_city") == (1.5, 2.5)


def test_findcity_request_fail_test(monkeypatch):
    fake = FakeResponse(404, {}, 2)
    monkeypatch.setattr(requests, "get", lambda url, params, timeout: fake)
    assert find_city("test_city") is None


def test_find_city_notfound(monkeypatch):
    fake = FakeResponse(200, {}, 2)
    monkeypatch.setattr(requests, "get", lambda url, params, timeout: fake)
    assert find_city("any_city") is None
