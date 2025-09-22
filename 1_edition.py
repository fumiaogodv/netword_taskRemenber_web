from flask import Flask  # 导入 Flask 类

app = Flask(__name__)

# 定义路由和处理函数
@app.route("/")
def hello():
    return "Hello, Flask!"

# 启动应用
if __name__ == "__main__":
    app.run()
