stud=["sumi","asd","opi","rty","klo","abc",
          "fef","olk","ghj","wer"];
print(stud)
print(stud[1])
print(stud[-1])

stud[1]="shruthi"
print(stud)

stud.append("rak")
print(f" added last :{stud}")

stud.append("vaish")
print(f" added last :{stud}")

stud.append("kiran")
print(f" added last :{stud}")

stud.append(90)
print(f" added last :{stud}")

stud.remove("rak")
print(f" remove rak :{stud}")

stud.remove("vaish")
print(f" remove vaish :{stud}")

stud.insert(1,"om")
print(stud)

stud.insert(5,"omega")
print(f" after modify :{stud}")

stud.insert(2,"kii")
stud.insert(3,"pruth")
stud.insert(4,"megha")
stud.insert(6,"bhavya")

stud.pop(3)
print(f" :{stud}")
stud.pop(2)
print(f" :{stud}")

print(f"length of list : {len(stud)}")
print(stud.reverse())





















