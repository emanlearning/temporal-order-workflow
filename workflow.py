from datetime import timedelta
from temporalio import workflow
from temporalio.common import RetryPolicy


with workflow.unsafe.imports_passed_through():
    from activities import reserve_inventory, send_order_confirmation, process_payment


@workflow.defn()
class OrderWorkflow:
    @workflow.run
    async def run(self) -> dict:

        order_id = "ANum23"
        amount = 150.6
        email = "aimankhan444777@gmail.com"

        inv = await workflow.execute_activity(
            reserve_inventory,
            order_id,
            start_to_close_timeout=timedelta(seconds=10),
        )

        pay = await workflow.execute_activity(
            process_payment,
            args=[order_id, amount],
            start_to_close_timeout=timedelta(seconds=10),
            retry_policy=RetryPolicy(
                initial_interval=timedelta(seconds=1),
                maximum_attempts=5,
                backoff_coefficient=1.0,
            ),
        )

        conf = await workflow.execute_activity(
            send_order_confirmation,
            email,
            start_to_close_timeout=timedelta(seconds=10),
        )
        result = {
            "order_id": order_id,
            "inventory_status": inv["status"],
            "payment_status": pay["status"],
            "payment_attempts": pay["attempts"],
            "confirmation_status": conf["status"],
            "workflow_status": "Done!",
            "summary": f"{order_id} is reserved successfully after {pay['attempts']} attempts."
        }
        return result
