from abc import ABC, abstractmethod


# Strategy
class PaymentStrategy(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


# Concrete Strategies
class UPIPayment(PaymentStrategy):

    def __init__(self, upi_id):
        self.upi_id = upi_id

    def pay(self, amount):
        if "@" in self.upi_id:
            print(f"Requesting Rs.{amount:.2f} from UPI ID {self.upi_id}")
            print("Status: SUCCESS")
        else:
            print("Status: FAILED - Invalid UPI ID")


class CreditCardPayment(PaymentStrategy):

    def __init__(self, card_number):
        self.card_number = card_number

    def pay(self, amount):
        if len(self.card_number) == 16:
            print(f"Charging Rs.{amount:.2f} to Credit Card")
            print("Status: SUCCESS")
        else:
            print("Status: FAILED - Invalid Card Details")


class PayPalPayment(PaymentStrategy):

    def __init__(self, email):
        self.email = email

    def pay(self, amount):
        if "@" in self.email:
            print(f"Paying Rs.{amount:.2f} using PayPal")
            print("Status: SUCCESS")
        else:
            print("Status: FAILED - Invalid PayPal Email")


class NetBankingPayment(PaymentStrategy):

    def __init__(self, account_number):
        self.account_number = account_number

    def pay(self, amount):
        if len(self.account_number) >= 9:
            print(f"Debiting Rs.{amount:.2f} from Net Banking")
            print("Status: SUCCESS")
        else:
            print("Status: FAILED - Invalid Account Number")


# Context
class PaymentProcessor:

    def __init__(self, strategy):
        self.strategy = strategy

    def set_strategy(self, strategy):
        self.strategy = strategy

    def process_payment(self, amount):
        print("\nProcessing Payment...")
        self.strategy.pay(amount)


# Main program
if __name__ == "__main__":

    print("Available Payment Methods:")
    print("1. UPI")
    print("2. Credit Card")
    print("3. PayPal")
    print("4. Net Banking")

    # UPI
    processor = PaymentProcessor(UPIPayment("rahul@okhdfcbank"))
    processor.process_payment(1500)

    # Switch to Credit Card
    print("\n--- Switching to Credit Card ---")
    processor.set_strategy(
        CreditCardPayment("1234567812345678")
    )
    processor.process_payment(2500)

    # Invalid PayPal
    print("\n--- Switching to PayPal ---")
    processor.set_strategy(
        PayPalPayment("bad-email")
    )
    processor.process_payment(500)

    # Net Banking
    print("\n--- Switching to Net Banking ---")
    processor.set_strategy(
        NetBankingPayment("987654321")
    )
    processor.process_payment(999.50)