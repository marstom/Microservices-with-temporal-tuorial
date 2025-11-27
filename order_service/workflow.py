from datetime import timedelta

from temporalio import workflow

# Declare activities names only (not imported functions)
with workflow.unsafe.imports_passed_through():
    from activities.reserve_stock_activity import reserve_stock
    # from activities.payment_activity import charge_payment


@workflow.defn
class OrderWorkflow:
    @workflow.run
    async def run(self, order_id: int, item_code: str, qty: int):
        try:
            # 1. Reserve stock
            print(order_id, item_code, qty)
            await workflow.execute_activity(
                reserve_stock,
                args=[order_id, item_code, qty],
                task_queue="order-queue",
                schedule_to_close_timeout=timedelta(seconds=10),
            )

            # # 2. Charge payment
            # await workflow.execute_activity(
            #     charge_payment,
            #     order_id, user_id, amount,
            #     schedule_to_close_timeout=timedelta(seconds=10)
            # )
            #
            # # 3. Send notification
            # await workflow.execute_activity(
            #     send_notification,
            #     order_id, user_id, "COMPLETED",
            #     schedule_to_close_timeout=timedelta(seconds=10)
            # )
            print("Success workflod aaa")

            return "COMPLETED"

        except Exception as e:
            # Compensation logic
            # await workflow.execute_activity(
            #     send_notification,
            #     order_id, user_id, "FAILED",
            #     schedule_to_close_timeout=timedelta(seconds=10)
            # )
            print("OrderWorkflow failed", e)
            return "FAILED"
