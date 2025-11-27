from temporalio import activity
import requests


@activity.defn
async def reserve_stock(order_id: int, code: str, qty: int):
    # print("HI")
    reqqq = {"order_id": order_id, "item_code": code, "quantity": qty}
    print("--------")
    print(reqqq)
    response = requests.post("http://stock_service:8002/reservations", json=reqqq)

    print("*********************************")
    print(response.status_code)
    print(response.json())
    if response.status_code != 200:
        raise Exception("Stock reservation failed")

    return response.json()
