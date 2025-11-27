# worker.py
from temporalio.worker import Worker
from temporalio.client import Client
from workflow import OrderWorkflow, workflow

with workflow.unsafe.imports_passed_through():
    from activities.reserve_stock_activity import reserve_stock
    # from activities.payment_activity import charge_payment


async def main():
    client = await Client.connect("temporal:7233")
    # client = await Client.connect("0.0.0.0:7233")

    worker = Worker(
        client,
        task_queue="order-queue",
        workflows=[OrderWorkflow],
        activities=[reserve_stock],
        # activities=[reserve_stock, charge_payment]
    )

    await worker.run()


if __name__ == "__main__":
    import asyncio

    asyncio.run(main())
