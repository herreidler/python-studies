"""This program checks if a number is prime or not."""

print("Let's find out if a number is prime or not!")

num = int(input("Type your number: "))

if num < 2:
    print(f"{num} is not prime.")
else:
    for i in range(2, num):
        if num % i == 0:
            print(f"{num} is not prime.")
            break
    else:
        print(f"{num} is prime.")
