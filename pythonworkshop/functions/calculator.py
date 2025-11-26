def userInput():
    first_input=int(input("enter the first number :"))
    second_input = int(input("enter the second number :"))
    return first_input,second_input

def add(a=0,b=0):
    return a + b

def sub(a=0,b=0):
    return a - b

def multi(a=0,b=0):
    return a * b


print("welcome to cal")
while True:
    print("select the choice: \n 1:Add \n 2:sub \n 3:mult \n 4:stop")
    choice=int(input("enter the choice :"))

    if choice==1:
        x,y=userInput()
        print(f"Addition of the number :{add(x,y)} ")

    elif choice==2:
        x,y=userInput()
        print(f"subtraction  of the number :{add(x, y)} ")

    elif choice == 3:
         x, y = userInput()
         print(f"mutltiplication  of the number :{add(x,y)} ")

    elif choice ==4:
        print("thanks for using calculator! ")