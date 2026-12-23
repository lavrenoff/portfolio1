from app import db
from app.models import Task, User
from tests.conftest import register, login


def test_create_task(auth_client, app):
    resp = auth_client.post(
        "/tasks/new",
        data={
            "title": "Написать тесты",
            "description": "Покрыть CRUD",
            "status": "todo",
            "priority": "high",
        },
        follow_redirects=True,
    )
    assert resp.status_code == 200
    assert "Задача создана".encode() in resp.data

    with app.app_context():
        task = Task.query.filter_by(title="Написать тесты").first()
        assert task is not None
        assert task.priority == "high"


def test_task_isolation(auth_client, app):
    # alice создаёт задачу
    auth_client.post(
        "/tasks/new",
        data={"title": "Секрет Алисы", "status": "todo", "priority": "medium"},
        follow_redirects=True,
    )
    with app.app_context():
        task_id = Task.query.filter_by(title="Секрет Алисы").first().id

    # выходим
    auth_client.get("/auth/logout", follow_redirects=True)

    # регистрируем и логиним второго пользователя
    register(auth_client, "bob", "bob@example.com")
    login(auth_client, "bob@example.com")

    # в списке задачи Алисы нет
    resp = auth_client.get("/", follow_redirects=True)
    assert "Секрет Алисы".encode() not in resp.data

    # прямое обращение к чужой задаче — 403
    resp = auth_client.get(f"/tasks/{task_id}/edit")
    assert resp.status_code == 403

    resp = auth_client.post(f"/tasks/{task_id}/delete")
    assert resp.status_code == 403


def test_edit_and_delete(auth_client, app):
    auth_client.post(
        "/tasks/new",
        data={"title": "Черновик", "status": "todo", "priority": "low"},
        follow_redirects=True,
    )
    with app.app_context():
        task_id = Task.query.filter_by(title="Черновик").first().id

    resp = auth_client.post(
        f"/tasks/{task_id}/edit",
        data={"title": "Финальная", "status": "done", "priority": "high"},
        follow_redirects=True,
    )
    assert resp.status_code == 200

    with app.app_context():
        task = db.session.get(Task, task_id)
        assert task.title == "Финальная"
        assert task.status == "done"

    resp = auth_client.post(f"/tasks/{task_id}/delete", follow_redirects=True)
    assert resp.status_code == 200

    with app.app_context():
        assert db.session.get(Task, task_id) is None