import os
import random

import redis
from flask import Flask, jsonify, redirect, render_template_string, request

app = Flask(__name__)
db = redis.Redis(host=os.getenv("REDIS_HOST", "redis"), port=6379, decode_responses=True)

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Love Calculator</title>
<style>
  body { font-family: Arial, sans-serif; background: #ffe6f0; text-align: center; padding: 40px 16px; }
  main { background: white; max-width: 400px; margin: auto; padding: 32px; border-radius: 16px; }
  input, button { width: 100%; box-sizing: border-box; padding: 12px; margin: 8px 0;
                  border-radius: 6px; border: 1px solid #ccc; font-size: 16px; }
  button { background: #c2185b; color: white; border: none; cursor: pointer; }
  h1, .result { color: #c2185b; }
  .result { font-size: 24px; font-weight: bold; }
  ul { list-style: none; padding: 0; }
</style>
</head>
<body>
<main>
  <h1>Love Calculator</h1>
  <p>Just for fun: scores are random.</p>
  <form method="post">
    <input name="name1" placeholder="First name" maxlength="40" required>
    <input name="name2" placeholder="Second name" maxlength="40" required>
    <button>Calculate Love</button>
  </form>
  {% if latest %}<p class="result">{{ latest }}</p>{% endif %}
  <h2>Recent results</h2>
  <ul>{% for item in history %}<li>{{ item }}</li>{% else %}<li>No results yet.</li>{% endfor %}</ul>
</main>
</body>
</html>"""


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name1 = request.form.get("name1", "").strip()
        name2 = request.form.get("name2", "").strip()
        if name1 and name2:
            db.lpush("results", f"{name1} + {name2} = {random.randint(0, 100)}%")
            db.ltrim("results", 0, 9)
            return redirect("/?new=1")
    history = db.lrange("results", 0, 9)
    latest = history[0] if history and request.args.get("new") else None
    return render_template_string(PAGE, history=history, latest=latest)


@app.route("/health")
def health():
    db.ping()
    return jsonify(status="ok")
