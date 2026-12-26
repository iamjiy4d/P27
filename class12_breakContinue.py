# # HCF of 2 numbers

# a = int(input("enter your first number:- "))
# b = int(input("enter your second number:- "))

# if a > b:
#     for i in range(b,0,-1):
#         if a % i == 0 and b % i == 0:
#             print(f"HCF is {i}")
#             break

# else:
#     for i in range(a,0,-1):
#         if a % i == 0 and b % i == 0:
#             print(f"HCF is: {i}")
#             break


# LCM of 2 numbers:- 

a = int(input("enter your first number:- "))
b = int(input("enter your second number:- "))

if a > b:
    for i in range(1,a+1,):
        if (a * i) % b == 0:
            print(f"LCM is {i*a}")
            break

else:
    for i in range(1,b+1,):
        if (b * i) % a == 0:
            print(f"LCM is {i*b}")
            break




