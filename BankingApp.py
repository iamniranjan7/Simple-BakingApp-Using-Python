

def take_name():
    while True:
        name = input("Enter your name: ").strip()
        
        if name != " " and name.replace("","").isalpha():
            return name
        print("Name must contain letters only and it cannot be empty")
        break        


def take_amount(prompt):
    while True:
        deposit_amt = input(prompt).strip()
        
        try:
            amount = float(deposit_amt)
        except ValueError:
            print("Invalid input. Please enter a number")
            continue
        
        if amount != amount or amount in (float("inf"), float("-inf")):
            print("invalid amount")
            
        if amount < 0:
            print("Amount cannot be negative")
            
        elif amount == 0:
            print(f"Amount must be greater than zero")
        
        else:
            return amount



def show_opening_balance():
    MIN_OPENING_BALANCE = 500
    while True:
        amount = take_amount("Enter Opening Balance :RS ")
        if amount >= MIN_OPENING_BALANCE:
            return amount
        print("Minimum opening balance is Rs",MIN_OPENING_BALANCE)


def extra_charge(amount,txn_type):
    charge = 0
    HIGH_VALUE_LIMIT = 10000   
    if txn_type == "withdraw" and amount > HIGH_VALUE_LIMIT:
        charge = charge + amount * HIGH_VALUE_LIMIT
    return round(charge,2)


def deposit(balance,amount):
    charge = extra_charge(amount,"deposit")
    balance = round(balance + amount - charge,2)
    print("Deposited Rs", amount, charge)
    return balance
    
    
def Withdrawal(balance,amount):
    charge = extra_charge(amount,"Withdraw")
    total = amount + cahrge

    if charge > balance:
        print("Insufficient Balance!")
        print(f"Required Rs {total} amount {amount} charge {charge}")
        print(f"Available Rs {balance}")
        return balance
    balance = round(balance - total,2)
    print(f"Wihtdraw Rs {amount} | charge {charge}")
    return balance


def show_balance(name,balance):
    print(f"Current balance for {name}: Rs{balance}")


#Everything All At Once

def BankSystem():
    print("------Bankinng System------")
    name = take_name()
    balance = show_opening_balance()
    
    print("Account created Successfully!")
    show_balance(name,balance)
    
    



# take_name()
# take_amount(prompt="Enter an amount you want to deposit")
# show_opening_balance()
# extra_charge(amount=1000,txn_type="Withdraw")
# deposit(balance=1000,amount=10000)
# Withdrawal()
# show_balance()

BankSystem()