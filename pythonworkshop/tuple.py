tuple
stud=("sumi","asd","opi","rty","klo","abc",
          "fef","olk","ghj","wer");

print(stud[0:3:2])

print(stud.count("sumi"))



set
stud={"sumi","asd","opi","rty","klo","abc",
          "fef","olk","ghj","wer"};
stud.add("abk")
print(stud)

stud.remove("abk")
print(stud)

stud.clear()
print(stud)



dict
data={"name":"sumi",
      "age":100,
      "salary":1000,
      "empid":101,
      "branch":"cse"
      }
print(data)

data["age"]=25
print(data)

print(data.values())
print(data.keys())
print(data.update("name":"sumi","name":"rks"))
print(data)
print(data.pop())









