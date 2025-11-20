import requests
from random import randint
from icecream import ic
# import typer


pid = randint(1, 100)
uid = randint(500, 1000)
response = requests.post(f"http://localhost:8001/order?user_id={uid}&product_id={pid}")

ic(response.status_code)
ic(response.json())