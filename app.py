from flask import Flask, request

app = Flask(__name__)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/calculate")
def calculate():
    op = request.args.get("op")
    try:
        a = float(request.args["a"])
        b = float(request.args["b"])
    except (KeyError, ValueError):
        return {"error": "a and b must be numbers"}, 400

    if op == "add":
        result = a + b
    elif op == "subtract":
        result = a - b
    else:
        return {"error": "unknown operation"}, 400

    return {"result": result}