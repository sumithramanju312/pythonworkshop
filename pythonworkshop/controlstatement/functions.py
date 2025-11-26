name=input("enter ur name")
def greet():
    print("hello" +name)
greet()

num=int(input("enter a number :"))
def add(num):
    print(num)

add(num)

def username():
    return "vaish"

print(username())



age=int(input("enter a age :"))
def valid(age):
    if(age>=18):
        print("eligible to vote")
    else:
        print("not eligible to vote")

valid(age)