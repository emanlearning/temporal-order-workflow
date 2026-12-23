import asyncio
from temporalio.client import Client
from temporalio.worker import Worker

from activities import reserve_inventory, send_order_confirmation, process_payment
from workflow import OrderWorkflow

async def main():
    client = await Client.connect("localhost:7233")
    task = "order-task-queue"

    worker = Worker(
        client,
        task_queue=task,
        workflows=[OrderWorkflow],
        activities=[reserve_inventory, process_payment, send_order_confirmation],
    )

    async with worker:
        result = await client.execute_workflow(
            OrderWorkflow.run,
            id="order-workflow-001",
            task_queue=task,
        )
        print(result)


if __name__ == "__main__":
    asyncio.run(main())
# temporal server start-dev FOR RUNNING
