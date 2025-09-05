"""
import random
class BankAccount:
    promo_prize = 2000
    def __init__(self, name, amount, hasPromo = False): 
        if hasPromo:
            amount += self.promo_prize

        self.account_name = name
        self.account_balance = amount
        self.account_number = random.randint(100, 900)

    def deposit(self, amount):
        if amount > 0:
            self.account_balance += amount
        else:
            return f"Deposit amount must be positive."

    def withdraw(self, amount):
        if amount > self.account_balance:
            return "invalid transaction"
        else:
            self.account_balance -= amount
            return "success"


    def transfer(self, recipient, amount_to_send):
        tx =  self.withdraw(amount_to_send)
        if tx == "success":
            recipient.deposit(amount_to_send)    

ab = BankAccount("Ab", 10000, True)
jc = BankAccount("Jc", 2000)
print("initial ransaction")
print(f"Account: {ab.account_name}, Balance: {ab.account_balance}, Number: {ab.account_number}")
print(f"Account: {jc.account_name}, Balance: {jc.account_balance}, Number: {jc.account_number}")

ab.deposit(5000)
jc.deposit(1000)
print("tansaction after deposit")
print(f"Account: {ab.account_name}, Balance: {ab.account_balance}, Number: {ab.account_number}")
print(f"Account: {jc.account_name}, Balance: {jc.account_balance}, Number: {jc.account_number}")

ab.withdraw(2000)
jc.withdraw(700)

print("tansaction after withdrawal")
print(f"Account: {ab.account_name}, Balance: {ab.account_balance}, Number: {ab.account_number}")
print(f"Account: {jc.account_name}, Balance: {jc.account_balance}, Number: {jc.account_number}")

ab.transfer(jc, 1000)
#jc.transfer(ab, 2000)

print("tansaction after transfer")
print(f"Account: {ab.account_name}, Balance: {ab.account_balance}, Number: {ab.account_number}")
print(f"Account: {jc.account_name}, Balance: {jc.account_balance}, Number: {jc.account_number}")

"""

import random

class BankAccount:
    promo_prize = 2000

    def __init__(self, name, amount, hasPromo=False, isAdmin=False, opted_for_sms=False, opted_for_email=False):
        if hasPromo:
            amount += BankAccount.promo_prize
        self.account_name = name
        self.account_balance = amount
        self.account_number = random.randint(100, 900)
        self.isAdmin = isAdmin
        self.isFreeze = False
        self.opted_for_sms = opted_for_sms
        self.opted_for_email = opted_for_email

    def deposit(self, amount):
        if self.isFreeze:
            return "Account is frozen, cannot deposit."
        if amount > 0:
            self.account_balance += amount
            self.send_notification(f"Deposit of {amount} made to your account.", "deposit")
            return f"Deposit successful. New balance is {self.account_balance}"
        else:
            return "Deposit amount must be positive."

    def withdraw(self, amount):
        if self.isFreeze:
            return "Account is frozen, cannot withdraw."
        if amount > self.account_balance:
            return "Invalid transaction"
        else:
            self.account_balance -= amount
            self.send_notification(f"Withdrawal of {amount} made from your account.", "withdrawal")
            return f"Withdrawal successful. New balance is {self.account_balance}"

    def transfer(self, recipient, amount_to_send):
        if self.isFreeze:
            return "Account is frozen, cannot transfer."
        tx = self.withdraw(amount_to_send)
        if tx.startswith("Withdrawal successful"):
            recipient.deposit(amount_to_send)
            self.send_notification(f"Transfer of {amount_to_send} made to {recipient.account_name}'s account.", "transfer")
            recipient.send_notification(f"Transfer of {amount_to_send} received from {self.account_name}'s account.", "transfer")
            return f"Transfer successful."
        else:
            return tx

    def freeze_account(self, account):
        if self.isAdmin:
            account.isFreeze = True
            return f"Account {account.account_name} frozen successfully."
        else:
            return "Only admin can freeze accounts."

    def unfreeze_account(self, account):
        if self.isAdmin:
            account.isFreeze = False
            return f"Account {account.account_name} unfrozen successfully."
        else:
            return "Only admin can unfreeze accounts."

    def send_notification(self, message, transaction_type):
        if self.opted_for_sms:
            print(f"SMS: {message}")
        if self.opted_for_email:
            print(f"Email: {message}")

# Create admin account
admin = BankAccount("Admin", 0, isAdmin=True)

# Create user accounts
ab = BankAccount("Ab", 10000, True, opted_for_sms=True, opted_for_email=True)
jc = BankAccount("Jc", 2000, opted_for_sms=True)

print("Initial transaction")
print(f"Account: {ab.account_name}, Balance: {ab.account_balance}, Number: {ab.account_number}")
print(f"Account: {jc.account_name}, Balance: {jc.account_balance}, Number: {jc.account_number}")

ab.deposit(5000)
jc.deposit(1000)

print("Transaction after deposit")
print(f"Account: {ab.account_name}, Balance: {ab.account_balance}, Number: {ab.account_number}")
print(f"Account: {jc.account_name}, Balance: {jc.account_balance}, Number: {jc.account_number}")

admin.freeze_account(jc)
print(jc.deposit(1000))  

admin.unfreeze_account(jc)
jc.deposit(1000)
print("Transaction after deposit")
print(f"Account: {ab.account_name}, Balance: {ab.account_balance}, Number: {ab.account_number}")
print(f"Account: {jc.account_name}, Balance: {jc.account_balance}, Number: {jc.account_number}")

ab.transfer(jc, 1000)
print("Transaction after transfer")
print(f"Account: {ab.account_name}, Balance: {ab.account_balance}, Number: {ab.account_number}")
print(f"Account: {jc.account_name}, Balance: {jc.account_balance}, Number: {jc.account_number}")
