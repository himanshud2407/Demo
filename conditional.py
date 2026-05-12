a = int(input("Enter a number to check factorial:"))

fact = 1

for i in range(1, a+1):
    fact = fact * i

print(f"Factorial of {a}:",fact)