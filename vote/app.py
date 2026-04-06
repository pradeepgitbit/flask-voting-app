from flask import Flask, render_template, request
import redis
import os

app = Flask(__name__)

redis_host = os.getenv("REDIS_HOST", "redis")
redis_port = 6379

r = redis.Redis(host=redis_host, port=redis_port)

@app.route("/", methods=["GET", "POST"])
def vote():
    if request.method == "POST":
        vote = request.form["vote"]
        r.rpush("votes", vote)

    return render_template("index.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)