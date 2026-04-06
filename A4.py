# python program to check if a number is prime
# take input from the user
num = int(input("Enter a number: "))
# check if number is gresater than 1 (since primes are > 1)
if num > 1:
    #Loop only up to the square root of num for efficiency
    for i in range(2, int(num**0.5 ) + 1):
        #if num s divisible by any numbr, its not prime
        if num % i == 0:
            print(f"{num} is not a prime a number.")
            break
    else:
        # if no divisors were found, the number is prime
        print(f"{num} is a prime number.")
else:
    # number less than 2 are not prime
    print(f"{num} is not a prime number.")