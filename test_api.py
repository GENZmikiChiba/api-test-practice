import requests

BASE = "https://jsonplaceholder.typicode.com"

def test_ユーザー取得_正常系():
    res = requests.get(f"{BASE}/users/1")
    assert res.status_code == 200
    assert res.json()["id"] == 1

def test_存在しないユーザー_異常系():
    res = requests.get(f"{BASE}/users/9999")
    assert res.status_code == 404