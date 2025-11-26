balance=10000
amount=int(input("enter the amount"))
if(amount >balance):
    print("insufficient balance")
else:
    print("successfully debited")
    balance=amount
    print(f"your balance{balance}")
    newbalance=10000-balance
    print(f" your new balance{newbalance}")
