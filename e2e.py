#! python
import requests
from random import randint
from icecream import ic

import faker

fake = faker.Faker()
import typer

app = typer.Typer()


@app.command()
def add_items():
    it = fake.first_name()
    items = [
        {"name": "Soap", "ordered_item_code": "soap", "price": 8, "quantity": 10},
        {"name": "Pencil", "ordered_item_code": "pencil", "price": 12, "quantity": 100},
        {
            "name": "Notebook",
            "ordered_item_code": "notebook",
            "price": 20,
            "quantity": 50,
        },
    ]
    for data in items:
        response = requests.post(f"http://localhost:8002/items", json=data)
        ic(response.status_code)
        ic(response.json())


@app.command()
def add_reservation():
    data = {"order_id": randint(1, 1232222), "item_code": "soap", "quantity": 1}
    response = requests.post(f"http://localhost:8002/reservations", json=data)
    ic(response.status_code)
    ic(response.json())


@app.command()
def get_reservation():
    response = requests.get(f"http://localhost:8002/reservations")
    ic(response.status_code)
    ic(response.json())


@app.command()
def get_items():
    response = requests.get(f"http://localhost:8002/items")
    ic(response.status_code)
    ic(response.json())


#######


@app.command()
def get_orders():
    response = requests.get(f"http://localhost:8001/orders")
    ic(response.status_code)
    ic(response.json())


@app.command()
def add_order(user_id: int, code: str, qty: int):
    data = {
        "user_id": user_id,
        "ordered_item_code": code,
        "quantity": qty,
    }
    ic(data)
    try:
        response = requests.post(f"http://localhost:8001/orders", json=data)
        ic(response.status_code)
        ic(response.json())
    except Exception as e:
        ic(e)


if __name__ == "__main__":
    app()
