from flask import Flask, get_flashed_messages  # 导入 Flask 类
from flask import request,render_template,redirect,flash,url_for

app = Flask(__name__)
app.secret_key="123456"
@app.after_request
def add_header(response):
    response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"
    return response

@app.route("/")
def first_web():
    return render_template("greeting.html",name="lihua")
@app.route("/form", methods=["GET"])
def show_form():
    return render_template("form.html")

# 处理表单提交 (POST 请求)
@app.route("/form", methods=["POST"])
def handle_form():
    # 从表单获取用户输入的数据
    username = request.form.get("user_name")
    # 把数据传给 result.html 模板显示
    #flash("welcome{user_name}")
    flash((f"welcome {username} "))
    #return redirect(url_for("welcome"))
    return redirect(url_for("welcome"))
@app.route("/welcome")
def welcome():
    # get_flashed_messages() 会在模板中自动调用，
    # 所以通常不需要在这里显式地获取并传递给模板
    return render_template("welcome.html")


# 启动应用
if __name__ == "__main__":
    app.run(debug=True)
