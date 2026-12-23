from flask import Blueprint, render_template, redirect, url_for, flash, request, abort
from flask_login import login_required, current_user

from app import db
from app.forms import TaskForm
from app.models import Task

tasks_bp = Blueprint("tasks", __name__)


@tasks_bp.route("/")
@login_required
def list_tasks():
    status = request.args.get("status", "")
    priority = request.args.get("priority", "")

    query = Task.query.filter_by(owner_id=current_user.id)
    if status:
        query = query.filter_by(status=status)
    if priority:
        query = query.filter_by(priority=priority)

    tasks = query.order_by(Task.created_at.desc()).all()
    return render_template(
        "tasks/list.html",
        tasks=tasks,
        current_status=status,
        current_priority=priority,
    )


@tasks_bp.route("/tasks/new", methods=["GET", "POST"])
@login_required
def create_task():
    form = TaskForm()
    if form.validate_on_submit():
        task = Task(
            title=form.title.data.strip(),
            description=(form.description.data or "").strip(),
            status=form.status.data,
            priority=form.priority.data,
            due_date=form.due_date.data,
            owner_id=current_user.id,
        )
        db.session.add(task)
        db.session.commit()
        flash("Задача создана.", "success")
        return redirect(url_for("tasks.list_tasks"))

    return render_template("tasks/form.html", form=form, task=None)


@tasks_bp.route("/tasks/<int:task_id>/edit", methods=["GET", "POST"])
@login_required
def edit_task(task_id):
    task = db.session.get(Task, task_id)
    if task is None:
        abort(404)
    if task.owner_id != current_user.id:
        abort(403)

    form = TaskForm(obj=task)
    if form.validate_on_submit():
        task.title = form.title.data.strip()
        task.description = (form.description.data or "").strip()
        task.status = form.status.data
        task.priority = form.priority.data
        task.due_date = form.due_date.data
        db.session.commit()
        flash("Задача обновлена.", "success")
        return redirect(url_for("tasks.list_tasks"))

    return render_template("tasks/form.html", form=form, task=task)


@tasks_bp.route("/tasks/<int:task_id>/delete", methods=["POST"])
@login_required
def delete_task(task_id):
    task = db.session.get(Task, task_id)
    if task is None:
        abort(404)
    if task.owner_id != current_user.id:
        abort(403)

    db.session.delete(task)
    db.session.commit()
    flash("Задача удалена.", "info")
    return redirect(url_for("tasks.list_tasks"))