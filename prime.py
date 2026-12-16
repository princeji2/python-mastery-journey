a = int (input("Enter a number: "))
if a <= 1:
    print("This number is not prime")
else:
    for i in range(2, a):
        if a % i == 0:
            print("This number is not prime")
            break
        else:
            print("This number is prime")
            break
    