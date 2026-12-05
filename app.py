import math
import random

from flask import Flask, jsonify, request
from flask_cors import CORS

PORT = 5001

app = Flask(__name__)
CORS(app)

def isValidWeight(weight):
    #checks that weight is a valid number
    return (isinstance(weight, (int, float)) and not isinstance(weight, bool)
            and math.isfinite(weight) and weight >= 0)


def getError(data):
    #return error message if request cannot be used
    if not isinstance(data, dict) or not isinstance(data.get("items"), list):
        return "items must be provided as a list"

    items = data["items"]
    if not items:
        return "items list is empty"

    for item in items:
        if not isinstance(item, dict) or not isValidWeight(item.get("weight")):
            return "ite s must have weight >= 0"

        if sum(item["weight"] for item in items) == 0:
            return "every weight is 0, so no item can be picked"

        return None

@app.post("/pick")

def pick():
    data = request.get_json(silent=True)

    error = getError(data)
    if error:
        return jsonify(error=error), 400

    items = data["items"]

    #will never chose item whose weight is 0
    chosen = random.choices(items, weights=[item["weight"] for item in items])[0]
    return jsonify(item=chosen), 200

if __name__ == "__main__":
    app.run(port=PORT)