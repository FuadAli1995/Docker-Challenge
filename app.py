import os
from flask import Flask
from redis import Redis

app = Flask(__name__)
redis_host = os.getenv('REDIS_HOST', 'redis')
redis_port = int(os.getenv('REDIS_PORT', 6379))
redis = Redis(host=redis_host, port=redis_port)  

@app.route("/")
def hello_world():
    return "CoderCo Containers Session!"

@app.route("/count")
def count():
    visits = redis.incr('counter')
    return f"<h3>Visit count: {visits}</h3>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)

