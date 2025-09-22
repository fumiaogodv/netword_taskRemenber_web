from flask import Flask  # 导入 Flask 类
from flask import request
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

# 启动应用
if __name__ == "__main__":
    app.run(debug=True)
