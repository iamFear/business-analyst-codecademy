import pandas as pd


hello = lambda hello: print(hello)
# hello("Hello, World!")

check_grade = lambda grade: print("Pass") if grade > 3 else print("Fail")
# check_grade(4)
# check_grade(2)

mylambda = lambda x: x**2 + 3*x if x > 7 else 2*x - 10

print(mylambda(4))