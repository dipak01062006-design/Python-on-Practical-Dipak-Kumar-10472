class BankAccount:
    total = 0
    rate = 0.05

    def __init__(self, acc, balance):
        self.__balance = balance
        self._acc_no = acc
        self.history = []
        BankAccount.total += 1

    @staticmethod
    def validate(acc):
        return acc.isdigit() and len(acc) == 10

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append("Deposit: " + str(amount))

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            self.history.append("Withdraw: " + str(amount))
        else:
            print("Insufficient balance")

    def transfer(self, other, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            other.__balance += amount
            self.history.append("Transfer: " + str(amount))
            other.history.append("Received: " + str(amount))
        else:
            print("Transfer failed")

    def balance(self):
        print("Balance:", self.__balance)

    @classmethod
    def update_rate(cls, rate):
        cls.rate = rate

accounts = {}

while True:
    print("\n1.Create 2.Deposit 3.Withdraw")
    print("4.Transfer 5.Balance 6.Interest Rate 7.Exit")

    try:
        ch = int(input("Choice: "))

        if ch == 1:
            acc = input("Account number: ")
            if BankAccount.validate(acc) and acc not in accounts:
                b = float(input("Initial balance: "))
                if b >= 0:
                    accounts[acc] = BankAccount(acc, b)
                    print("Account created")
                else:
                    print("Invalid balance")
            else:
                print("Invalid account")

        elif ch in [2, 3, 5]:
            acc = input("Account number: ")
            if acc not in accounts:
                print("Account not found")
                continue

            if ch == 2:
                accounts[acc].deposit(float(input("Amount: ")))
            elif ch == 3:
                accounts[acc].withdraw(float(input("Amount: ")))
            else:
                accounts[acc].balance()

        elif ch == 4:
            a = input("Sender: ")
            b = input("Receiver: ")
            if a in accounts and b in accounts and a != b:
                amount = float(input("Amount: "))
                accounts[a].transfer(accounts[b], amount)
            else:
                print("Invalid accounts")

        elif ch == 6:
            r = float(input("Interest rate (%): "))
            if r >= 0:
                BankAccount.update_rate(r / 100)
                print("Rate updated")
            else:
                print("Invalid rate")

        elif ch == 7:
            break

        else:
            print("Invalid choice")

    except ValueError:
        print("Enter valid input!")

print("Total accounts:", BankAccount.total)
