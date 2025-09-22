from flask import Flask  # 导入 Flask 类

app = Flask(__name__)

# 定义路由和处理函数
@app.route("/")
def hello():
    return "Hello fumiao,this is my first web app"
@app.route("/about")
def about_page():
    return "this is about page"
@app.route("/<int:post_id>")
def show_post (post_id):
    return f"this is {post_id} page"
# 启动应用
if __name__ == "__main__":
    app.run(debug=True)
