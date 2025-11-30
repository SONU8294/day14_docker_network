from flask import Flask
import redis

app = Flask(__name__)

# Connect to Redis using container name as hostname
r = redis.Redis(host='redis', port=6379, decode_responses=True)

@app.route('/')
def index():
    visits = r.incr('counter')
    return f'Hello! You are visitor number {visits}'

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
