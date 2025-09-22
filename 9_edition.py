from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)

# 配置数据库：使用 SQLite 本地文件
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///todo.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# 初始化数据库对象
db = SQLAlchemy(app)

# 定义数据模型
class TodoItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)  # 主键
    content = db.Column(db.String(200), nullable=False)  # 待办事项内容，不能为空

    def __repr__(self):
        return f"<TodoItem {self.id}: {self.content}>"

# 在应用上下文中创建数据库表（首次运行时）
with app.app_context():
    db.create_all()

# 首页：显示所有待办事项
@app.route("/")
def index():
    todos = TodoItem.query.all()  # 查询所有任务
    return render_template("index.html", todos=todos)

# 添加待办事项
@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        content = request.form.get("content")
        if content:  # 确保输入不为空
            new_todo = TodoItem(content=content)
            db.session.add(new_todo)
            db.session.commit()
            return redirect(url_for("index"))
    return render_template("add.html")
@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        content = request.form.get("content")
        if content:  # 确保输入不为空
            new_todo = TodoItem(content=content)
            db.session.add(new_todo)
            db.session.commit()
            return redirect(url_for("index"))
    return render_template("add.html")
if __name__ == "__main__":
    app.run(debug=True)
