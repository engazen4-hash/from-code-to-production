import json
import logging
import sys
import time

from flask import Flask, Response, g, request
from prometheus_client import CONTENT_TYPE_LATEST, Counter, Histogram, generate_latest

app = Flask(__name__)

# numbers for Prometheus
REQUESTS = Counter("calculator_requests_total", "All requests", ["path", "status"])
OPERATIONS = Counter("calculator_operations_total", "Correct calculations", ["op"])
LATENCY = Histogram("calculator_response_seconds", "Response time in seconds")

# logs
logging.basicConfig(stream=sys.stdout, level=logging.INFO, format="%(message)s")
logger = logging.getLogger("calculator")


def write_log(level, message):
    logger.log(level, json.dumps({
        "level": logging.getLevelName(level),
        "message": message,
        "student": "Ahmed Rafat",
    }))


def bad_request(message):
    write_log(logging.WARNING, message)
    return {"error": message}, 400


@app.before_request
def start_timer():
    g.start = time.perf_counter()


@app.after_request
def count_request(response):
    path = request.path if request.url_rule else "unknown"
    if path != "/metrics":
        REQUESTS.labels(path, response.status_code).inc()
        LATENCY.observe(time.perf_counter() - g.start)
    return response


@app.errorhandler(500)
def server_error(error):
    write_log(logging.ERROR, "unexpected error")
    return {"error": "internal server error"}, 500


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/metrics")
def metrics():
    return Response(generate_latest(), content_type=CONTENT_TYPE_LATEST)


@app.get("/calculate")
def calculate():
    op = request.args.get("op")
    try:
        a = float(request.args["a"])
        b = float(request.args["b"])
    except (KeyError, ValueError):
        return bad_request("a and b must be numbers")

    if op == "add":
        result = a + b
    elif op == "subtract":
        result = a - b
    elif op == "multiply":
        result = a * b
    elif op == "divide":
        if b == 0:
            return bad_request("cannot divide by zero")
        result = a / b
    else:
        return bad_request("unknown operation")

    OPERATIONS.labels(op).inc()
    write_log(logging.INFO, f"{op} {a} {b} = {result}")
    return {"result": result}