import asyncio

from temporalio.client import Client
from temporalio.worker import Worker

from temporalio import activity


# acti02.py
@activity.defn
async def greet(name: str):
    return f"Hi {name}"


# workflows.py
from datetime import timedelta
from temporalio import workflow


# from activities import greet


@workflow.defn
class SayHelloWorkflow:
    @workflow.run
    async def run(self, name: str) -> str:
        print(f"Processdsds: {name}")
        return await workflow.execute_activity(
            greet,
            name,
            schedule_to_close_timeout=timedelta(seconds=10),
        )


async def main():
    client = await Client.connect("localhost:7233")
    worker = Worker(
        client,
        task_queue="my-task-queue",
        workflows=[SayHelloWorkflow],
        activities=[greet],
    )
    print("Worker started.")
    await worker.run()


if __name__ == "__main__":
    """ This runs worker"""
    asyncio.run(main())
