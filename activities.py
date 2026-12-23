from temporalio import activity


@activity.defn
async def reserve_inventory(order_id: str):
    activity.logger.info(f"Reserving inventory for {order_id}")
    return {"status": "reserved"}


@activity.defn
async def process_payment(order_id: str, amount: float):
    current_attempt = activity.info().attempt
    activity.logger.info(f"payment attempt {current_attempt} for order {order_id}")
    if current_attempt == 1:
        raise RuntimeError("payment gateway failed")

    return {"status": "Processed",
            "attempts": current_attempt}


@activity.defn
async def send_order_confirmation(email: str):
    activity.logger.info(f"Sending order confirmation email to {email}")
    return {"status": "Sent"}
