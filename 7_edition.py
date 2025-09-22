from flask import Flask  # 导入 Flask 类
from flask import request,render_template
app = Flask(__name__)

# 定义路由和处理函数
@app.route("/")
def hello():
    return "Hello fumiao,this is my first web app"
@app.route("/<string:username>")
def show_username(username):
    return f"this is {username} page"
@app.route("/<username>/profile")
def show_file(username):
    return f"this is {username} page profile"
@app.route("/search")
def show_search():
    keyword=request.args.get("keyword")
    page=request.args.get("page")
    return f"keyword is {keyword} page is {page}"
@app.route("/<string:name>/greet")
def greet(name):
    # 渲染 greeting.html 模板，并把 name 变量传进去
    return render_template("greeting.html", name=name)
@app.route("/form", methods=["GET"])
def show_form():
    return render_template("form.html")

# 处理表单提交 (POST 请求)
@app.route("/form", methods=["POST"])
def handle_form():
    # 从表单获取用户输入的数据
    username = request.form.get("user_name")
    # 把数据传给 result.html 模板显示
    return render_template("result.html", name=username)
# 启动应用
if __name__ == "__main__":
    app.run(debug=True)
