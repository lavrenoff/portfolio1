from flask_wtf import FlaskForm
from wtforms import (
    StringField, PasswordField, BooleanField, SubmitField,
    DateField, SelectField, TextAreaField,
)
from wtforms.validators import DataRequired, Email, EqualTo, Length, ValidationError, Optional

from app.models import User


class RegisterForm(FlaskForm):
    username = StringField("Имя пользователя", validators=[DataRequired(), Length(min=3, max=64)])
    email = StringField("Email", validators=[DataRequired(), Email()])
    password = PasswordField("Пароль", validators=[DataRequired(), Length(min=6)])
    password2 = PasswordField(
        "Повторите пароль",
        validators=[DataRequired(), EqualTo("password", message="Пароли не совпадают")],
    )
    submit = SubmitField("Зарегистрироваться")

    def validate_username(self, field):
        if User.query.filter_by(username=field.data).first():
            raise ValidationError("Это имя уже занято.")

    def validate_email(self, field):
        if User.query.filter_by(email=field.data.lower()).first():
            raise ValidationError("Этот email уже зарегистрирован.")


class LoginForm(FlaskForm):
    email = StringField("Email", validators=[DataRequired(), Email()])
    password = PasswordField("Пароль", validators=[DataRequired()])
    remember = BooleanField("Запомнить меня")
    submit = SubmitField("Войти")


class TaskForm(FlaskForm):
    title = StringField("Название", validators=[DataRequired(), Length(max=200)])
    description = TextAreaField("Описание", validators=[Optional()])
    status = SelectField(
        "Статус",
        choices=[("todo", "К выполнению"), ("in_progress", "В работе"), ("done", "Готово")],
    )
    priority = SelectField(
        "Приоритет",
        choices=[("low", "Низкий"), ("medium", "Средний"), ("high", "Высокий")],
    )
    due_date = DateField("Срок", validators=[Optional()])
    submit = SubmitField("Сохранить")