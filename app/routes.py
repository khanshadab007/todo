# app/routes.py
from flask import Blueprint, render_template, request, redirect, url_for
from .extensions import db
from .models import Todo

main = Blueprint("main", __name__)

@main.route("/", methods=["GET","POST"])
def home():
    if request.method == "POST":
        title = request.form["title"]
        desc = request.form["desc"]
        todo = Todo(title=title, desc=desc)
        db.session.add(todo)
        db.session.commit()
        return redirect(url_for("main.home"))
    todos = Todo.query.all()
    return render_template("index.html", todos=todos)

@main.route("/edit/<int:sno>", methods=["GET","POST"])
def edit_todo(sno):
    todo = Todo.query.filter_by(sno=sno).first_or_404()
    if request.method == "POST":
        todo.title = request.form["title"]
        todo.desc = request.form["desc"]
        db.session.commit()
        return redirect(url_for("main.home"))
    return render_template("edit.html", todo=todo)

@main.route("/delete/<int:sno>")
def delete_todo(sno):
    todo = Todo.query.filter_by(sno=sno).first_or_404()
    db.session.delete(todo)
    db.session.commit()
    return redirect(url_for("main.home"))

@main.route("/features")
def features():
    return render_template("features.html")

@main.route("/contact")
def contact():
    return render_template("contact.html")
