#multiplication tables using nested loops
print("Multiplication Tables from 1 to 10")
print("**" * 20)
for i in range(1, 11):
    for j in range(1, 11):
        print(f"{i} x {j} = {i * j}")
    print()
print("**" * 20)