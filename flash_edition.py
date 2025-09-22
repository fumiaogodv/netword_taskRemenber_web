from flask import Flask ,flash # 导入 Flask 类,
from flask import request,render_template

app = Flask(__name__)
app.secret_key = '1111'
# 定义路由和处理函数
@app.route("/")
def hello():
    flash("阿斯大赛的asdasd")
    return render_template("flash_text.html")
@app.route("/about")
def about_page():
    return "this is about page"

# 启动应用
if __name__ == "__main__":
    app.run()
