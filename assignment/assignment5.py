# **Q1. Count Numbers Divisible by 3**
# Take an integer N as input and count how many numbers from 1 to N are divisible by 3.
# Input: 15
# Output: 5


n = int(input("enter an input:- "))
count = 0

for i in range(1,n+1):
    if i % 3 == 0:
        count = count+1

print(count)



# **Q2. Print Squares of Numbers**
# Take an integer N as input and print the square of each number from 1 to N.
# Input: 5
# Output: 1 4 9 16 25


n = int(input("enter an input:- "))

for i in range(1,n+1):
    print(i**2)


# **Q3. Sum of Even Numbers**
# Take an integer N as input and calculate the sum of all even numbers from 1 to N.
# Input: 10
# Output: 30


n = int(input("enter an input:- "))

sum = 0

for i in range(1,n+1):
    if i % 2 == 0:
        sum = sum + i

print(sum)



# **Q4. Sum of Cubes**
# Take an integer N as input and calculate the sum of cubes of numbers from 1 to N.
# Input: 3
# Output: 36


n = int(input("enter an input:- "))

sum = 0

for i in range(1,n+1):
    sum = sum + i ** 3

print(sum)



# Q5.**Factorial of a Number**
# Take an integer N as input and calculate its factorial.
# Input: 5
# Output: 120


n = int(input("enter an input:- "))

fact = 1

for i in range(1,n+1):
    fact = fact * i

print(fact)