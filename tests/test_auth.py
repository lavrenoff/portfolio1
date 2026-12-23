from tests.conftest import register, login


def test_register_and_login(client):
    resp = register(client, "bob", "bob@example.com")
    assert resp.status_code == 200

    resp = login(client, "bob@example.com")
    assert resp.status_code == 200
    assert b"bob" in resp.data


def test_duplicate_username(client):
    register(client, "bob", "bob@example.com")
    resp = register(client, "bob", "other@example.com")
    assert "Это имя уже занято".encode() in resp.data


def test_wrong_password(client):
    register(client, "bob", "bob@example.com")
    resp = client.post(
        "/auth/login",
        data={"email": "bob@example.com", "password": "wrong"},
        follow_redirects=True,
    )
    assert "Неверный email или пароль".encode() in resp.data


def test_login_required_redirect(client):
    resp = client.get("/", follow_redirects=False)
    assert resp.status_code == 302
    assert "/auth/login" in resp.headers["Location"]