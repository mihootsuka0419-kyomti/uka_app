# Flaskモジュールのインポート
from flask import Flask

# Flaskアプリケーションのインスタンスを作成
app = Flask(__name__)

# ルートURL（'/'）にアクセスしたときの処理を定義
@app.route('/')
def hello_world():
    return 'Hello, World!'

# アプリケーションの実行
if __name__ == '__main__':
    app.run(debug=True)