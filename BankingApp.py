

def take_name():
    while True:
        name = input("Enter your name: ").strip()
        try:
            if  name != " " and name.replace(" ","").isalpha():
                return name
        except ValueError:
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
    min_opening_balance = 500
    while True:
        amount = take_amount(f"\nEnter Opening Balance:")
        if amount >= min_opening_balance:
            return amount
        print("\nMinimum opening balance is Rs",min_opening_balance)


def extra_charges(amount):
    charges = 0
    high_value_limit = 10000
    rate = 0.01
    if amount > high_value_limit:
        charges = charges + (amount * rate)
    print(amount,charges)
    return round(charges,2)


def deposit(balance,amount):
    charges = extra_charges(amount)
    balance = round(balance + amount - charges,2)
    print("\nTransaction Successful ! ")
    print("\nDeposited Amount is ", amount, charges)
    return balance


def Withdrawal(balance,amount):
    charges = extra_charges(amount)
    total = amount + charges
    
    while True:
        if total >= balance:
            # if charges > balance:
            print("Insufficient Balance!\n")
            print(f"Required Rs {total} ,\namount {amount} ,\ncharges {charges}\n")
            print(f"Available Rs {balance}\n")
            return balance
        balance = round(balance - total,2)
        print(f"Wihtdraw Amount Rs {amount} | charges {charges}")
        return balance
    else:
        print("Insufficient Balance!")


def show_balance(name,balance):
    print(f"\nCurrent balance for {name}: Rs {balance:,.2f}\n")


#Everything All At Once

def BankSystem():
    print("\n------Bankinng System------\n")
    name = take_name()
    balance = show_opening_balance()
    
    print("\nAccount created Successfully!")
    show_balance(name,balance)
    
    while True :
        print("\n1. Deposit \n2. Withdraw \n3. Check Balance \n4. Exit")
        choice = input("Choose and option: ").strip()
        
        if choice == "1":
            amount = take_amount("\nEnter the Desposit amount: ")
            balance=deposit(balance,amount)
        elif choice == "2":
            amount = take_amount("\nEnter Withdraw amount: ")
            balance = Withdrawal(balance,amount)
            show_balance(name,balance)
        elif choice == "3":
            show_balance(name,balance)
        elif choice =="4":
            print("\n------Thank You------\n")
            break
        else:
            print("\nInvalid Choice. \n Please Enter 1-4")



# take_name()
# take_amount(prompt="Enter an amount you want to deposit")
# show_opening_balance()
# extra_charges(amount=1000,txn_type="Withdraw")
# deposit(balance=1000,amount=10000)
# Withdrawal()
# show_balance()

BankSystem()
# Withdrawal(12000,1300)

# extra_charges(10001)