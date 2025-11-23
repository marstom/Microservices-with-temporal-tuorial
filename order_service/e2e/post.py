import requests
from random import randint
from icecream import ic


# import typer


def normal():
    pid = randint(1, 100)
    uid = randint(500, 1000)
    data = {"user_id": 0,
            "name": "string",
            "price": 0,
            "note": "string"
            }
    response = requests.post(f"http://localhost:8001/orders", json=data)

    ic(response.status_code)
    ic(response.json())


normal()
