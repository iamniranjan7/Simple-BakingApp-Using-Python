def bankSys():
    
    while True:
        name = input("Enter your name: ").strip()
        
        if not name == " " :
            print("Name cannot be empty")
            break
        
    raw_balance = input("Enter your Balance: ").strip()

        
    if not raw_balance:
        print("Wrong inputs")
        return None, None

    balance = int(raw_balance)

    if name == "NSW" and balance == 10000:
        print("Entered name and account no is correct")
        return name, balance

    print("Wrong inputs")
    return None, None


def deposit():
    deposit_amt = int(input("Enter the amount you want to deposit: "))
    
    if deposit_amt <= 0:
        print("invalid amount")
        return balance
    if deposit_amt > 1000:
        print(f"Deposit Successful {balance + deposit_amt}")
        return balance
    if deposit_amt <100000:
        print(f"Deposit Successful {balance + deposit_amt}")
        return balance
    else:
        print("Wrong inputs")
        

def Withdrawal(balance):
    raw = input("Enter the amount you want to withdraw: ").strip()
    if not raw:
        print("Withdrawal unsuccessful: amount cannot be empty.")
        return balance
    
    withdraw_amt = int(raw)
    
    if withdraw_amt <= 0:
        print("Withdrawal unsuccessful: enter a positive amount.")
        return balance

    if withdraw_amt <= 5000:
        fee = 10
    elif withdraw_amt <= 10000:
        fee = 20
    else:
        fee = 30

    total_deduction = withdraw_amt + fee

    if balance >= total_deduction:
        balance -= total_deduction
        print(f"Transaction Successful. Remaining balance: {balance}")
        print(f"Transaction fee Rs.{fee} deducted")
    else:
        print("Balance is low")

    return balance


name, balance = bankSys()

if balance is not None:
    balance = Withdrawal(balance)

