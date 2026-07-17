n=int(input("Enter the number upto which you want to print prime numbers:"))

print("The prime numbers from 1 to", n, "are:")

for num in range(2,n+1):
    isPrime=True
    for i in range(2,num):
        if(num%i==0):
            isPrime=False
            break

    if isPrime:
        print(num, end=" ")