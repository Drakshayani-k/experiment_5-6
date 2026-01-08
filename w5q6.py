#24331A05D4
#Factorial of a number without recursion
num=int(input("Enter a number for which you want its factorial:"))
def fact(num):
    fact=1
    for i in range(1,num+1):
        fact=fact*i
    print("The factorial of ",num,"is",fact)
fact(num)