import requests

URL = "http://127.0.0.1:5001/pick"

results = []
session = requests.Session()

def check(label, passed):
    results.append(passed)
    print(f"{'PASS' if passed else 'FAIL'} - {label}\n")

def sendRequest(items):
    response = session.post(URL, json={"items": items})

    print(f"request: POST {URL} with items {items}")
    print(f"received: {response.status_code} {response.json()}")

    return response

def storyOne():
    print("Weighted Pick")
    items = [{"name": "Common", "weight": 8},
             {"name": "Rare", "weight": 1},
             {"name": "Epic", "weight": 1}]

    r = sendRequest(items)
    check("3 items returns 200 and exactly one of those items",
          r.status_code == 200 and r.json()["item"] in items)

    commonCount = 0
    for i in range(1000):
        response = session.post(URL, json={"items": items})
        if response.json()["item"]["name"] == "Common":
            commonCount += 1

    percent = commonCount / 10
    print(f"sent 1000 requests, the weight 8 item was returned {percent:.1f}% of the time")
    check("The item with weight 8 is returned between 75% and 85% of the time",
      75 <= percent <= 85)

def storyTwo():
    print("Exclude Item")
    items = [{"name": "A", "weight": 0},
                {"name": "B", "weight": 1},
                {"name": "C", "weight": 1}]

    returnedNames = set()
    for i in range(100):
        response = session.post(URL, json={"items" : items})
        returnedNames.add(response.json()["item"]["name"])

    print(f"sent 100 requests, the items returned were {sorted(returnedNames)}")
    check("The item with weight 0 is never returned", "A" not in returnedNames)

    print("Reliability: bad requests, then a good one")
    r = sendRequest([])
    check("Empty list returns 400 and an error message", 
            r.status_code == 400 and "error" in r.json())

    r = sendRequest([{"name": "A", "weight": 0}, {"name": "B", "weight": 0}])
    check("Every weight 0 returns 400 and an error message",
            r.status_code == 400 and "error" in r.json())

    r = sendRequest(items)
    check("The next valid request still returns 200", r.status_code == 200)

def main():
    storyOne()
    storyTwo()

    print(f"{sum(results)} of {len(results)} Checks Passed")

if __name__ == "__main__":
    try:
        main()
    except requests.ConnectionError:
        print("Could not reach service. Start it first with: python app.py")
        exit()