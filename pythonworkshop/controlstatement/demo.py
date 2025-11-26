balance=10000
while True:
    type=input("enter the type credit/debit :")
    if(type=="stop"):
        break
    elif(type=="credit"):
        credit_amount=int(input("enter the credit amount :"))
        balance=balance+credit_amount
        print(f" current balance  {balance}")

    elif(type=="debit"):
        debit_amount=int(input("enter the debit amount :"))
        if( balance>debit_amount):
            balance=balance-debit_amount
            print(f"successfully debited {balance}")
        else:
            print("insufficient balance")