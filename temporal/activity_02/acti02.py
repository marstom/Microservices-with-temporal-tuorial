import asyncio
from dataclasses import dataclass

from temporalio.client import Client
from temporalio.worker import Worker

from temporalio import activity




@dataclass
class Params:
    name: str
    age: int

# acti02.py
@activity.defn(name="toms_activity")
async def my_activity(p: Params):
    return f"Hi {p.name} {p.age}"


# workflows.py
from datetime import timedelta
from temporalio import workflow


# from activities import greet


@workflow.defn
class SayHelloWorkflow:
    @workflow.run
    async def run(self, name: str, age: int) -> str:
        print(f"Processdsds: {name} {age}")
        return await workflow.execute_activity(
            my_activity,
            Params(name=name, age=age),
            schedule_to_close_timeout=timedelta(seconds=10),
        )


async def main():
    client = await Client.connect("localhost:7233")
    worker = Worker(
        client,
        task_queue="my-task-queue",
        workflows=[SayHelloWorkflow],
        activities=[my_activity],
    )
    print("Worker started.")
    await worker.run()


if __name__ == "__main__":
    """ This runs worker"""
    asyncio.run(main())
