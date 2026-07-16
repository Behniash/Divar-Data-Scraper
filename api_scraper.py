import requests
from pprint import pprint

with open("list_tokens.txt", encoding="utf-8") as f:
    tokens = f.read().split(",")

token = tokens[0]

url = f"https://api.divar.ir/v8/posts-v2/web/{token}"

response = requests.get(url)

cars = []

for token in tokens:

    url = f"https://api.divar.ir/v8/posts-v2/web/{token}"

    try:
        res = requests.get(url)

        if res.status_code != 200:
            continue

        data = res.json()

        cars.append(data)

    except Exception as e:
        print(e)

pprint(cars)