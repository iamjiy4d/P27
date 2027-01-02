# a = 10

# while a != 0:
#     print(a)
#     a -= 1



# n = int(input("enter your digit"))
# m = n
# rev = 0

# while n > 0:
#     last = n % 10
#     # print(last)
#     n = n // 10
#     rev = rev * 10 + last
# print(f"reverse of number is :{rev}")
# if rev == m:
#     print("palindrome")
# else:
#     print("not palindrome")


# n = int(input("enter your digits:- "))
# m = n
# square = n ** 2
# count = 0
# while n > 0:
#     count += 1
#     n = n // 10
    
# last = square % (10 ** count)

# print(count)
# if last == m:
#     print("automorphic")

# else:
#     print("not automorphic")


# a = int(input())
# product = 1

# while a > 0:
#     last = a % 10
#     product *= last
#     a = a // 10

# print(product)


# count = 0
# sum = 0
# avg = 0
# while True:
#     a = int(input())
#     if a == 0:
#         break

#     elif a < 0:
#         break

#     sum += a
#     count += 1
#     avg = sum / count

# print(avg)



# # n = int(input())
# # m = int(input())
# # count = 0

# # for i in range(n,m+1):
# #     if n % i == 0:
# #         if i % i == 0:
# #             count+1
            

# # if count == 2:
# #     print("prime")
# # else:
# #     print("not")

# # An Automorphic number is a number whose square ends with the same digits as the number itself.
# # For example, 25 is an automorphic number because 25² = 625 (ends in 25). 
# # Other examples include 5 (5² = 25), 6 (6² = 36), and 76 (76² = 5776).


# # n = int(input("enter your input:- "))
# # m = n
# # count = 0
# # square = n ** 2

# # while n > 0:
# #     count += 1
# #     n = n // 10

# #     last = square % 10 ** count


# # if last == m:
# #     print("automorphic")
# # else:
# #     print("not")



# # A Strong number (also called a Krishnamurthy number) is a number 
# # where the sum of the factorials of its individual digits equals the original number.
# # For example, 
# # 145 is a strong number because 1! + 4! + 5! = 1 + 24 + 120 = 145.
# # The only other base-10 strong numbers are 1, 2, and 40585.


# # n = int(input("enter your digit:- "))

# # m = n

# # sum = 0

# # while n > 0:
# #     last = n % 10
# #     fact = 1

# #     for i in range(1,last+1):
# #         fact *= i
# #     sum += fact
# #     n = n // 10

# # if sum == m:
# #     print("strong number")
# # else:
# #     print("not strong number")


# # n = int(input("enter your digit:- "))
# # m = n
# # sum = 0

# # while n > 0:
# #     last = n % 10
# #     fact = 1
# #     for i in range(1,last+1):
# #         fact *= i
# #     sum += fact
# #     n = n // 10

# # if sum == m:
# #     print("strong number")
# # else:
# #     print("not strong number")


# # n = int(input("enter your number:- "))
# # m = n
# # sum = 0

# # while m > 0:
# #     last = m % 10
# #     sum += last
# #     m = m // 10

# # if n % sum == 0:
# #     print("harshad no")

# # else:
# #     print("not")


# # A number where the sum of the digits of its square equals the original number.
# # • Example: 9 → 9² = 81 → 8 + 1 = 9.


# # n = int(input("enter your number:- "))
# # power = n ** 2
# # sum = 0


# # while power > 0:
# #     last = power % 10
# #     sum += last
# #     power = power // 10

# # if n == sum:
# #     print("neon")
# # else:
# #     print("not")



# # Take an integer as input and calculate the sum of even and odd digits separately.
# # Input: 78429
# # Output:
# # Even Sum = 14
# # Odd Sum = 16


# n = int(input("enter an input:- "))

# Esum = 0
# Osum = 0

# while n > 0:
#     last = n % 10

#     if last % 2 == 0:
#         Esum += last
#     else:
#         Osum += last

#     n = n // 10

# print(Esum)
# print(Osum)



# # Count the number of zeroes present in an integer.
# # Input: 10203004
# # Output: 4


# # n = int(input("enter an input:- "))

# # count = 0

# # while n > 0:
# #     last = n % 10

# #     if last == 0:
# #         count += 1
# #     n = n // 10

# # print(count)


# # Find the largest and smallest digit of a given number without using max() and min().
# # Input: 583192
# # Output:
# # Largest = 9
# # Smallest = 1


# n = int(input("enter an input:- "))
# n = abs(n)
# large = 0
# small = n % 10


# while n > 0 :
#     last = n % 10

#     if last > large:
#         large = last
#     if last < small:
#         small = last

#     n = n // 10

# print(large)
# print(small)




# # Check whether a number is equal to the sum of its proper positive divisors.
# # Input: 28
# # Explanation: 1 + 2 + 4 + 7 + 14 = 28
# # Output: Perfect Number


# # n = int(input("enter an input:- "))

# # sum = 0

# # for i in range(1,n//2+1):
# #     if n % i == 0:
# #         sum += i 

# # if sum == n:
# #     print("perfect")

# # else:
# #     print("not")



# # Print all Armstrong numbers within a given range. 
# # Raise each digit to the power of the total number of digits and add the results.
# # Input: 100 to 1000
# # Output: 153 370 371 407


# start = int(input("enter start of range:- "))
# end = int(input("enter end of range:- "))

# for num in range(start,end+1):
#     temp = num
#     count = 0
#     total = 0
#     while num > 0:
#         count += 1
#         num //= 10

#     num = temp

#     while num > 0:
#         last = num % 10
#         total += last ** count

#         num //= 10

#     if temp == total:
#         print(temp)


# # Check whether the square of a number ends with the original number.
# # Input: 25
# # Square: 625
# # Output: Automorphic Number


# n = int(input("enter an input:- "))
# m = n
# count = 0
# square = n ** 2

# while n > 0:
#     count += 1
#     n //= 10

# last = square % 10 ** count

# if last == m:
#     print("automorphic ")
# else:
#     print("not")


          
# Q12. Print Fibonacci Series up to N Terms
# #
# # Take an integer N as input and print the first N terms of the Fibonacci series.
# # In Fibonacci series, each number is
# # the sum of the previous two numbers (starts with 0, 1).
# #
# # Example:
# # Input: 6
# # Output:
# # 0 1 1 2 3 5
# """

# n = int(input("enter your range:- "))
# sum = 0

# for i in range(0,n+1):
#     sum = i + i+1

#     print(sum)


# Q13. Find the Smallest Digit in a Number
#
# Take an integer N as input
# and find the smallest digit present in it.
#
# Example:
# Input: 64825
# Output: 2

# n = int(input("enter your digit:- "))

# small = n % 10

# while n > 0:
#     last = n % 10
#     if small > last:
#         small = last
#     n //= 10
# print(small)


# l = int(input("enter your start:- "))
# r = int(input("enter your end:- "))

# for i in range(l,r+1):
#     print(f"{i}: ",end = "")
#     for j in range(1,i+1):
#         if i % j == 0:
#             print(f"{j}",end = " ")

#     print()

# text = input()
# second = input()
# found = True

# for i in text:
#     if i not in second:
#         found = False

# if found:
#     print("Anagram")

# else:
#     print("Not Anangram")
            
# a, b = map(int, input().split())

# for i in range(a,b+1):
#     if i*i > b:
#         break
#     if i*i <= b:
#         print(i*i,end= " ")

# def reverse_number(n):
    
#     rev = 0
#     while n > 0:
#         last = n % 10
#         rev = rev * 10 + last
#         n //= 10

#     print(rev)
# reverse_number(1234)

# def check_armstrong(n):
#     m = n
#     total = 0
#     count = 0
#     power = len(str(n))
#     while n > 0:
#         last = n % 10
#         count += 1
#         total += last ** power
#         n //= 10

#     if total == m:
#         print("Armstrong Number")
#     else:
#         print("Not Armstrong Number")

# check_armstrong(int(input("enter your input:- ")))




# a  = list(map(int,input("enter your numbers:- ").split()))
# b = []

# for i in a:
#     if i not in b:
#         b.append(i)
# print(b)


# a = [10,3,-1,33,0,-4]
# positive = []
# negative = []

# for i in a:
#     if i > 0:
#         positive.append(i)
#     elif i < 0:
#         negative.append(i)

# print(positive)
# print(negative)


# a = list(map(int,input("enter your list:- ").split()))
# b = len(a)
# total = 0

# for i in a:
#     total += i

# print(f"mean = {total / b}")

# list = [2,96,69,77,89,0]
# large = 0
# index = 0
# for i in range(len(list)-1):
#     if large < list[i]:
#         large = list[i]
#         index = i
# print(large)
# print(index)


# a = [12,67,13,82,32,67,12,89,54,6]

# for i in range(len(a)-1):
#   for j in range(len(a)-i-1):
#     if a[j] > a[j+1]:
#       a[j], a[j+1] = a[j+1], a[j]
# print(a)

# n = 5
# fact = 1
# for i in range(1,n+1):
#     fact *= i
# print(fact)


# reverse_number(-120) -> -21


# n = int(input())

# sign = 1
# rev = 0
# if n < 0:
#     sign = -1

# while n > 0:
#     last = n % 10
#     rev = rev * 10 + last
#     n //= 10
# print(rev)

# reverse = rev * sign

# print(reverse)


# left rotation:-
 
# a = [1,2,3,4,5]
# k = 4
# result = []

# for i in range(k,len(a)):
#     result.append(a[i])
# for j in range(0,k):
#     result.append(a[j])

# print(result)

# right rotation:- 

# a = [10,20,30,40,50]
# k = 2
# result = []

# for i in range(len(a)-k,len(a)):
#     result.append(a[i])
# for j in range(0,len(a)-k):
#     result.append(a[j])

# print(result)


# using methods:- 

# arr = [1,2,3,4,5]
# k = 2

# for i in range(k):
#     last = arr.pop()
#     arr.insert(0,last)

# print(arr)


# a = [2,96,69,77,145,20]
# largest = None

# for i in a:
#     if largest is None or i > largest:
#         largest = i

# second = None

# for j in a:
#     if largest == j:
#         continue
#     elif second is None or j > second:
#         second = j

# print(second)

# Q. Write a Python program to find the second largest
# distinct element in a list without using built-in
# sorting functions.
# If the second largest element does not exist,
# print "second largest value does not exist".

# Example 1:
# Input:  [10, 20, 30, 40, 40]
# Output: 30


a = [12,56,89,97,145,145,96]
largest = None
second = 0

for i in a:
    if largest is None or i > largest:
        second = largest
        largest = i
    
    
    elif (second is None or i > second) and i != largest:
        second = i
   
if second is None:
    print("second largest value does not exist")
else:

    print(second)

# Q. Write a Python program to merge two sorted lists
# and arrange the merged list in ascending order
# using Bubble Sort without using sort() or sorted().

# Input:
# a = [1, 4, 7, 10]
# b = [2, 3, 8, 9]

# Output:
# [1, 2, 3, 4, 7, 8, 9, 10]

a = [1,4,7,10]
b = [2,3,8,9]

a.extend(b)

for i in range(len(a)-1):
    for j in range(len(a)-1-i):
        if a[j]>a[j+1]:
            a[j],a[j+1] = a[j+1], a[j]

print(a)



