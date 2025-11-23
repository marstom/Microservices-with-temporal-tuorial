#! python
import requests
from random import randint
from icecream import ic

import faker

fake = faker.Faker()
import typer

app = typer.Typer()




@app.command()
def add_item():
    it = fake.first_name()
    data = {
            "name": it,
            "price": fake.random_int(min=12, max=1000),
            "quantity": fake.random_int(min=1, max=100)
            }
    response = requests.post(f"http://localhost:8002/items", json=data)

    ic(response.status_code)
    ic(response.json())


@app.command()
def get_items():
    response = requests.get(f"http://localhost:8002/items")
    ic(response.status_code)
    ic(response.json())


@app.command()
def get_orders():
    response = requests.get(f"http://localhost:8001/orders")
    ic(response.status_code)
    ic(response.json())

if __name__ == '__main__':
    app()