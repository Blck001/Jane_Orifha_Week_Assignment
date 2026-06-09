class Account:

  def __init__(self, account_number: str, account_balance: float, account_holder: str):

    if not isinstance(account_number, str):
      raise TypeError("Account number must be a string")

    if not isinstance(account_balance, (int, float)):
      raise TypeError("Account balance must be a number")

    if not isinstance(account_holder, str):
      raise TypeError("Account holder must be a string")

    self.account_number =  account_number
    self.account_balance =  account_balance
    self.account_holder = account_holder

  def deposit(self, amount: float):

    if amount <= 0:
      return "Amount must be greater than zero"
    self.account_balance += amount
    return f"{amount} was successfully deposited"

  def withdraw(self, amount: float):

    if amount <= 0:
      return "Amount must be greater than zero"

    if amount <= self.account_balance:
      self.account_balance -= amount
      return f"{amount} was successfully withdrawn"

    else:
      return "Insufficient funds"

  def check_balance(self):
    return self.account_balance
  
  def __str__(self):
    return f"Current account balance: {self.account_balance:.2f}"



# creating an instance of the class Account called my_account1
my_account = Account("0000000001", 2000.50, "Jane" )

# calling the method deposit
my_account.deposit(5000.00)
#print(my_account.deposit(5000.00))

# calling the method withdraw
my_account.withdraw(2500.00)
#print(my_account.withdraw(2500.00))


# calling the method check_balance
my_account.check_balance()
#print(my_account.check_balance())



# Create additional accounts for testing
account2 = Account("987654321", 2500.0, "Jane Smith")
account3 = Account("555666777", 500.0, "Bob Johnson")
account4 = Account("555666767", 100.0, "Bob Vincent")

# Test account2
print("\nAccount 2 Transactions")
print(account2.deposit(300))
print(account2.withdraw(1000))
print(f"Current balance: {account2.check_balance():.2f}")

# Test account3
print("\nAccount 3 Transactions")
print(account3.deposit(200))
print(account3.withdraw(800))
print(f"Current balance: {account3.check_balance():.2f}")


# Test account4
print("\nAccount 4 Transactions")
print(account4.deposit(0.0))
print(account4.withdraw(800))
print(f"Current balance: {account4.check_balance():.2f}")


print(my_account)
print(account2)
print(account3)
print(account4)