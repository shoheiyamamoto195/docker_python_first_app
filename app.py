import random
from flask import Flask, jsonify, render_template  # render_templateを追加
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# 抱負のパーツたち
actions = ["毎日", "全力で", "楽しみながら", "ストイックに", "誰よりも"]
targets = ["Pythonを", "健康を", "新しい趣味を", "貯金を", "自分磨きを"]
goals = ["極める！", "継続する！", "爆破させる！", "世界一にする！", "習慣にする！"]

# 1. サイト自体を表示するための道
@app.get("/")
def index():
    # templates/index.html を探して表示する
    return render_template("index.html")

# 2. スロットのデータだけを返すための道（API）
@app.get("/api/resolution")
def generate_resolution():
    res = {
        "part1": random.choice(actions),
        "part2": random.choice(targets),
        "part3": random.choice(goals)
    }
    return jsonify(res)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)