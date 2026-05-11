age = 18

if age >= 18:
    print("You can vote")
else:
    print("You cannot vote")

grade = 2.0
if grade > 4.0 or grade < 0:
    print("pls enter correct value")
if grade <= 4.0 and grade >= 3.6:
    print("a+")
elif grade <= 3.6 and grade >= 3.2:
    print("a")
elif grade <= 3.2 and grade >= 2.8:
    print("b+")
elif grade <= 2.8 and grade >= 2.4:
    print("b")
elif grade <= 2.4 and grade >= 2.0:
    print("c+")
elif grade <= 2.0 and grade >= 1.6:
    print("c")
elif grade == 1.6:
    print("d+")
else:
    print("NG")
