class EmailNotifier:
    """A real notifier that would send actual emails."""
    def send(self, message: str) -> bool:
        print(f"Sending email: {message}")
        return True


class PaymentService:
    """Depends on a notifier, injected via constructor (Dependency Injection)."""

    def __init__(self, notifier):
        self.notifier = notifier  # injected dependency

    def process_payment(self, amount: float) -> bool:
        if amount <= 0:
            raise ValueError("Amount must be positive")
        success = self.notifier.send(f"Payment of ${amount} processed.")
        return success