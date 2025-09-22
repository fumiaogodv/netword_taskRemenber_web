from flask import Flask, request, redirect, url_for, render_template
from flask_sqlalchemy import SQLAlchemy
#tommor task make true in program write add delete find change code  in 10_textsql.py
app = Flask(__name__)

# 配置数据库
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///todo.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# 定义模型
class TodoItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.String(200), nullable=False)

    def __repr__(self):
        return f"<TodoItem {self.id}: {self.content}>"

# 初始化表（只建表，不插入数据）
with app.app_context():
    db.create_all()

@app.route("/")
def index():
    todos = TodoItem.query.all()
    return render_template("index.html", todos=todos)

@app.route("/add",methods=["GET","POST"])
def add():
    if request.method == "POST":
        content = request.form.get("content")
        if content:  # 确保输入不为空
            new_todo = TodoItem(content=content)
            db.session.add(new_todo)
            db.session.commit()
            return redirect(url_for("index"))
    return render_template("add.html")
@app.route("/delete", methods=["GET", "POST"])
def delete():
    todos = TodoItem.query.all()
    if request.method == "POST":
        id_to_delete = request.form.get("content")  # 从表单获取输入
        if id_to_delete:
            try:
                id_to_delete = int(id_to_delete)  # 尝试转换为整数
                todo_to_delete = TodoItem.query.get(id_to_delete)  # 根据 ID 查询
                if todo_to_delete:
                    db.session.delete(todo_to_delete)
                    db.session.commit()
                    return redirect(url_for("index"))
                else:
                    error = "未找到指定 ID 的任务"
            except ValueError:
                error = "请输入有效的整数ID"
            return render_template("delete.html", todos=todos,error=error) #返回错误信息
    # 如果没有 POST 请求，或者删除失败
    return render_template("delete.html",todos=todos)
@app.route("/edit/<int:todo_id>",methods=["GET","POST"])
def edit(todo_id):
    if request.method=="POST":
        edit_content=request.form.get("content")
        if edit_content:
            todo = TodoItem.query.get_or_404(todo_id)
            todo.content=edit_content
            db.session.commit()
            return redirect(url_for("index"))
    todo = TodoItem.query.get_or_404(todo_id)  # 使用 get_or_404
    return render_template("/edit.html",todo=todo)
if __name__ == "__main__":
    app.run(debug=True)
