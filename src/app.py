
import os
import redis
from flask import Flask, jsonify
from redis.exceptions import RedisError

app = Flask(__name__)

# Application settings
PORT = int(os.getenv("APP_PORT", 5000))
REDIS_HOST = os.getenv("REDIS_HOST", "redis")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))

# Redis connection
db = redis.Redis(
    host=REDIS_HOST,
    port=REDIS_PORT,
    decode_responses=True,
    socket_connect_timeout=2
)


# Home endpoint
@app.route("/")
def home():
    try:
        visits = db.incr("visits")

        return jsonify({
            "message": "Welcome to Devatrix API!",
            "visits": visits
        })

    except RedisError:
        return jsonify({
            "error": "Redis is unavailable"
        }), 503


# Health endpoint
@app.route("/health")
def health():
    try:
        db.ping()

        return jsonify({
            "status": "healthy",
            "redis": "connected"
        })

    except RedisError:
        return jsonify({
            "status": "unhealthy"
        }), 503


# Visits endpoint
@app.route("/visits")
def visits():
    try:
        count = db.get("visits")

        return jsonify({
            "visits": int(count or 0)
        })

    except RedisError:
        return jsonify({
            "error": "Redis is unavailable"
        }), 503


# Start application
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=PORT)

