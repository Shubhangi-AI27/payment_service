import unittest
from unittest.mock import Mock
from payment_service import PaymentService


class TestPaymentService(unittest.TestCase):

    def test_process_payment_success(self):
        mock_notifier = Mock(send=Mock(return_value=True))
        service = PaymentService(mock_notifier)
        self.assertTrue(service.process_payment(100))
        mock_notifier.send.assert_called_once()

    def test_process_payment_invalid_amount(self):
        service = PaymentService(Mock())
        self.assertRaises(ValueError, service.process_payment, -5)


if __name__ == "__main__":
    unittest.main()