# Weighted-Random-Picker

## Description

Takes a list of items and their weights, and returns one at random. Items with higher weights are picked more often, and items with weight 0 are never returned.

## Running the Service

```bash
pip install -r requirements.txt
python app.py
```

The service runs at `http://127.0.0.1:5001` (the same address as `localhost`).  
**It must be running before any requests are sent.**

## Requesting Data

Send an HTTP POST request to http://127.0.0.1:5001/pick with a JSON body

| Field   | Required | Description |
|---------|----------|-------------|
| `items` | yes | Non-empty list of objects to pick from |
| `weight` (in each item) | yes | Number 0 or greater. At least one item must be above 0 |

An item with weight 0 is never picked. Any other fields in an item are returned unchanged.

**Example Call: pick an animal**

```python
import requests

items = [
    {"species": "Red Kangaroo", "weight": 30},
    {"species": "Arctic Fox", "weight": 10},
    {"species": "Leopard Gecko", "weight": 60}
]

response = requests.post("http://127.0.0.1:5001/pick", json={"items": items})
```

## Receiving Data

The service replies over the same HTTP request with JSON and a status code

| Status Code | Description | Example |
|-------------|-------------|---------|
| 200 | An item was picked | `{"item": {"species": "Arctic Fox", "weight": 10}}` |
| 400 | `items` is missing or not a list | `{"error": "items must be provided as a list"}` |
| 400 | The list is empty | `{"error": "items list is empty"}` |
| 400 | An item has a missing or invalid weight | `{"error": "items must have weight >= 0"}` |
| 400 | All weights are 0 | `{"error": "every weight is 0, so no item can be picked"}` |

**Example Call:**

```python
if response.status_code == 200:
    print(response.json()["item"])
else:
    print(response.json()["error"])
```

## Test Program

`test.py` sends requests to the service (`app.py`) and checks the responses.

Start the service in one terminal and run the program in a second terminal:

```bash
python test.py
```