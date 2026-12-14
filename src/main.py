
from decimal import Decimal


def validate_amount(amount: Decimal) -> None:
    """Ensure that the transaction amount is valid."""

    if amount <= 0:
        raise ValueError("Transaction amount must be positive")


def calculate_fee(amount: Decimal) -> Decimal:
    """Calculate a transaction fee of 1.5%."""

    fee = amount * Decimal("0.015")

    return fee.quantize(Decimal("0.01"))


def process_transaction(
    sender_id: int,
    recipient_id: int,
    amount: Decimal
) -> dict[str, str]:
    """Validate and calculate a transaction summary."""

    if sender_id <= 0 or recipient_id <= 0:
        raise ValueError("Invalid user ID")

    if sender_id == recipient_id:
        raise ValueError("Sender and recipient cannot be the same")

    validate_amount(amount)

    fee = calculate_fee(amount)
    total = amount + fee

    return {
        "sender": str(sender_id),
        "recipient": str(recipient_id),
        "amount": str(amount),
        "fee": str(fee),
        "total": str(total),
        "status": "pending"
    }


if __name__ == "__main__":

    transaction = process_transaction(
        sender_id=101,
        recipient_id=202,
        amount=Decimal("1000.00")
    )

    print(transaction)
