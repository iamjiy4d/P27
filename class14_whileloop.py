# # strong number:- 

# n = int(input("enter your number:- "))
# m = n
# sum = 0

# while n > 0:
#     last = n % 10
#     fact = 1

#     for i in range(1,last+1):
#         fact *= i

#     sum += fact
#     n = n // 10

# if sum == m:
#     print("your number is strong")
# else:
#     print("not a strong number!")


# #  find all the digits that are prime in a number:


# # n = int(input( "enter number"))

# # while n > 0:
# #     last = n % 10
# #     if last == 2 or last == 3 or last == 5 or last == 7:
# #         print(last)
# #     n = n // 10


# # find all the prime numbers in a range

# n = int(input("enter start of range:- "))
# m = int(input("enter end of range:- "))

# for i in range(n,m+1):
#     count = 0
#     for j in range(1,i+1):
#         if i % j == 0:
#             count += 1
#             # break


#     if count == 2:
#     # else:
#         print(i)


        

# print all the strong numbers in a range (1 - n)
    
# n = int(input("enter your digit:- "))
# m = n
# sum = 0

# while n > 0:
#     last = n % 10
#     fact = 1

#     for i in range(1,last+1):
#         fact *= i

#     sum += fact
#     n = n // 10

# if sum == m:
#     print("strong number")

# else:
#     print("not strong number")

# start = int(input("enter starting range:- "))
# end = int(input("enter end of range:-"))

# for num in range(start,end+1):
#     temp = num
#     sum = 0

#     while num > 0:
#         last = num % 10
#         fact = 1

#         for i in range(1,last+1):
#             fact *= i

#         sum += fact
#         num = num // 10

#     if temp == sum and temp > 0:
#         print(temp)
    

# start = int(input("enter start of range:- "))
# end = int(input("enter end of range:- "))

# for num in range(start,end+1):
    # temp = num
    # sum = 0

    # while num > 0:
    #     last = num % 10
    #     fact = 1

    #     for i in range(1,last+1):
    #         fact*=i

    #     sum += fact
    #     num //= 10

    # if sum == temp and temp > 0:
    #     print(temp)


start = int(input("enter start of range:- "))
end = int(input("enter end of range:- "))

for num in range(start,end+1):
    temp = num
    total = 0
    while num > 0:
        last = num%10
        fact = 1

        for i in range(1,last+1):
            fact *= i

        total += fact
        num //= 10

    if temp == total and temp > 0:
        print(temp)
    