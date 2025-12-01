# Bank Account Class.

class BankAccount:
    def __init__(self, acc_no, name, balance=0):
        self.acc_no = acc_no
        self.name = name
        self.balance = balance

    def deposit(self, amt):
        self.balance += amt
        print(f"Deposited {amt}. Balance: {self.balance}")

    def withdraw(self, amt):
        if amt <= self.balance:
            self.balance -= amt
            print(f"Withdrew {amt}. Balance: {self.balance}")
        else:
            print("Insufficient funds")

    def display(self):
        print(f"Acc: {self.acc_no} | Name: {self.name} | Balance: {self.balance}")


def main():
    acc = BankAccount("SBI007", "Rahul", 5000)
    acc.display()
    acc.deposit(3000)
    acc.withdraw(2000)
    acc.display()


if __name__ == "__main__":
    main()