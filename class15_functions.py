# # Funtions 💔 :- 

# # a = 123
# # b = 344
# # c = 542
# # d = 6434

# # copy = a
# # rev = 0
# # while a > 0:
# #     rev = rev * 10 + a % 10
# #     a //= 10

# # if copy == rev :
# #     print("palindrome")

# # else:
# #     print("not palindrome")


# # the problem is we cannot use this code for multiple variables
# # it can be only used for (a).

# #  solution to this problem is function and lets see the syntax

# # inbuild function.
# # ex:
# # print()
# # input()
# # str()
# # len()
# # float()
# # int()

# # user defined functions

# # def hello(): # here we defined a function
# #     print("hello how are you? ")

# # hello() # here we call this function
# # hello()
# # hello()
# # hello()
# # hello()


# # def palindrome(a):  ## a is a parameter

# #     copy = a
# #     rev = 0
# #     while a > 0:
# #         rev = rev * 10 + a % 10
# #         a //= 10

# #     if copy == rev :
# #         print("palindrome")

# #     else:
# #         print("not palindrome")

# # a = 121 
# # b = 235
# # c = 781
# # d = 565


# # palindrome(a) ## a is the argument
# # palindrome(b)
# # palindrome(c)
# # palindrome(d)

# # parameters and arguments:-

# # you can have multiple arguments and parameters:-

# # def addition(a,b,c):
# #     print(f"your 3 numbers sum is {a+b+c}")

# # addition(12,12,12)

# # types of argumnets/parameters:-
# # 1) positional arguments:-

# # def info(name,age,number,email):
# #     print(f"your name is {name}")
# #     print(f"your age is {age}")
# #     print(f"your number is {number}")
# #     print(f"your email is {email}")

# # situation 1 -> you have to provide age before name

# # you have default / keyword arguments:-

# # info(age = 24,name = "saiyad",number = 6202200294,email = "xyz@gmail.com")
# # info(24,"saiyad",email = "xyz@gmail.com", number = 6202200294)

# # Note:- you cannot use any positional argumnets after keywords argumnets

# # situation 2 -> you dont have the number of the one student:-
# # here we can use default parameter:

# # def info(name,age,email,number = None):
# #     print(f"your name is {name}")
# #     print(f"your age is {age}")
# #     print(f"your number is {number}")
# #     print(f"your email is {email}")


# # info("arbaj",89,"zxd@co.in")

# # note:- after default parameters you cannot write normal parameters


# # stack memory:-it follows lifo(last in first out) principles

# # def hello1():
# #     hello2()
# #     print("hello1")

# # def hello2():
# #     hello3()
# #     print("hello2")

# # def hello3():
# #     hello4()
# #     print("hello3")

# # def hello4():
# #     print("hello4")
# # hello1()


# # return keyword:-

# # def hello():
# #     print("how are you")
# #     return("what is your name")

# # print(hello())

# # note:- return works as break in functions (function will be break and value will be stored)


# # print numbers from 1 to 500:-
# # you cannot use for loop
# # you cannot use while loop
# # you cannot write print 500 times

# # def numbers(n):
# #     if n > 500:
# #         return None
# #     print(n)
# #     numbers(n+1)
    

# # (numbers(1))



# # print numbers from 500 to 1:-
# # you cannot use for loop
# # you cannot use while loop
# # you cannot write print 500 times


# # def numbers(n):
# #     if n > 500:
# #         return None
# #     numbers(n+1)
# #     print(n)
    

# # (numbers(1))

# # # Write a Python function that accepts an integer 
# # # and counts the total number of even and odd digits present in it.

# # def countEvenOddDigits(n):
# #     n = abs(n)
# #     even = 0
# #     odd = 0
# #     if n == 0:
# #         even = 1

# #     while n > 0:
# #         last = n % 10
        
# #         if last % 2 == 0:
# #             even += 1

# #         elif last % 2 ==  0:
# #             even += 1

# #         else:
# #              odd += 1
# #         n = n // 10

# #     print (f"even - {even}")
# #     print (f"odd - {odd}")

# # countEvenOddDigits(int(input("enter your digits:- ")))


#     # return even , odd


# # start = int(input())
# # end = int(input())
# # found = False

# # for num in range(start,end+1):
# #     temp = num
# #     rev = 0
# #     while num > 0:
# #         last = num % 10
# #         rev = rev * 10 + last
# #         num //= 10

# #     if temp == rev:
# #         print(temp)
# #         found = True

# # if found == False:
# #     print("No palindrome numbers")


# # Write a Python function exactlyThreeFactors(n) that accepts a positive integer n 
# # and prints all numbers from 1 to n (inclusive) that have exactly three distinct positive factors.

# # def exactlyThreeFactors(n):


# #     for num in range(1,n+1):
# #         count = 0
# #         for i in range(1,num+1):

# #             if num % i == 0:
# #                 count += 1

# #         if count == 3:
# #             print(num,end=" ")

# # exactlyThreeFactors(int(input("enter your range:- ")))


# # Write a Python function strong(n) that accepts an integer and
# # determines whether its absolute value is a Strong Number.

# # A Strong Number is a number that is equal to the sum of the factorials of its individual digits.

# def strong(n):
#     n = abs(n)
#     m = n
#     total = 0
#     if n == 0:
#         total = 1

#     while n > 0:
#         last = n % 10
#         fact= 1
        
#         for i in range(1,last+1):
#             fact *= i
#         total = total + fact
#         n //= 10
    
#     if total == m:
#         print("strong number")

#     else:
#         print("not strong number")

# strong(int(input("enter input:-")))   

# # def name(a):
# #     print(f"hello your name is {a}")

# # name("saiyad")
# # name("jiyad")
# # name("arbaj")
# # name("sheikh")