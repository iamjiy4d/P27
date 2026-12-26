# # Q1. Count Numbers Divisible by 3
# # Take an integer N as input and count how many numbers from 1 to N are divisible by 3.
# # Example:
# # Input: 15
# # Output: 5


# n = int(input("enter an input:- "))

# count = 0

# for i in range(1,n+1):
#     if i % 3 == 0:
#         count += 1

# print(count)



# # Q2. Find the Largest Among N Numbers
# # Take N numbers as input and determine the largest number among them.
# # Example:
# # Input:
# # 5
# # 10
# # 25
# # 7
# # 18
# # 12
# # Output: 25


# n = int(input("enter you range:- "))

# large = 0

# for i in range(n):
#     a = int(input("enter your number:- "))
#     if a > large:
#         large = a

# print(f"{large} is largest among these numbers")



# # Take N numbers as input. Calculate their average.
# # Example:
# # Input:
# # 5
# # 10
# # 20
# # 30
# # 40
# # 50
# # Output: 30.0

# n = int(input("enter your range:- "))
# sum = 0
# for i in range(n):
#     a = int(input("enter your numbers:- "))
#     sum = sum + a
#     avg = (sum)/n

# print(avg)


# # Q4. Check Perfect Number
# # Take an integer N as input and check whether it is a perfect number.
# # A perfect number is a number whose proper factors add up to the number itself.
# # Example:
# # Input: 6
# # Output: Perfect Number

# n = int(input("enter an input:- "))
# sum = 0
# for i in range(1,n):

#     if n % i == 0:
#         sum = sum + i
# if sum == n:
#     print ("perfect")
# else:
#     print ("not perfect")


# Q5. Find the Smallest Number
# Take N numbers as input and determine the smallest number among them.
# Example:
# Input:
# 5
# 18
# 7
# 25
# 3
# 12
# Output: 3


n = int(input("enter your range:- "))
small = float("inf")

for i in range(n):
    a = int(input("enter your number"))
   
    if a < small:
        small = a
print(small)
        
        




        


    

   