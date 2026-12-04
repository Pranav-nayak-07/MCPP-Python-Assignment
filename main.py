import mymath
while True:
    print("\n   MY MATH MODULE  ")
    print("1. Factorial")
    print("2. Check Prime")
    print("3. Reverse Number")
    print("4. Exit")
    choice = input("Enter your choice (1-4): ")
    if choice == "1":
        num = int(input("Enter a number to find its factorial: "))
        print(f"Factorial of {num} is {mymath.factorial(num)}")
    elif choice == "2":
        num = int(input("Enter a number to check if it's prime: "))
        if mymath.is_prime(num):
            print(f"{num} is a prime number.")
        else:
            print(f"{num} is not a prime number.")
    elif choice == "3":
        num = int(input("Enter a number to reverse: "))
        print(f"Reversed number is {mymath.reverse_number(num)}")
    elif choice == "4":
        print("Exiting the program.")
        break
    