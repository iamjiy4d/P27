# # # variables


# # # name = "raj"
# # # age = 21
# # # height = 5.8
# # # is_student = True

# # # print(type(name))
# # # print(type(age))
# # # print(type(height))
# # # print(type(is_student))

# # # print(7/2)
# # # print(7//2)
# # # print(7%2)
# # # print(2**2)


# # # a = int(input("enter an int"))

# # # if a % 2 == 0:
# # #     print("even")

# # # else:
# # #     print("odd")

# # # num = 1025

# # # last_digit = num % 10
# # # # b = str(num) 

# # # print(last_digit)

# # # x = 10
# # # y = 20

# # # print(x == y)
# # # print(x != y)
# # # print(x > y)
# # # print(x < y)
# # # print(x >= y)
# # # print(x <= y)

# # # x = 10
# # # y = 20
# # # z = 30

# # # print(x == y and y == z)
# # # print(x == y or y == z)
# # # print(not x == y and not y == z)


# # # name = "raj singh"
# # # # 
# # # print (name[::-1])

# # # print("saiyad " + "jiyad")

# # # first = "saiyad"

# # # print(len(first)) # lenght function start from 1 and index start from 0


# # # name = "Saiyad    "
# # # print(name.lower())
# # # print(name.upper())
# # # print(name.title())
# # # print(name.strip())
# # # # print(f"name is {name}")


# # # HCF :- 
# # # approach 1

# # # a = int(input("enter your first number :- "))
# # # b = int(input("enter your second number :- "))

# # # if a > b:
# # #     for i in range(b,0,-1):
# # #         if a % i == 0 and b % i == 0:
# # #             print(f"HCF :- {i}")
# # #             break

# # # else:
# # #     for i in range(a,0,-1):
# # #         if a % i == 0 and b % i == 0:
# # #             print(f"HCF :- {i}")
# # #             break


# # # approach 2:- 

# # # a = int(input("enter your first number :- "))
# # # b = int(input("enter your second number :- "))
# # # hcf = 1

# # # for i in range(1,a+1):
# # #     if a % i == 0 and b % i == 0:
# # #         hcf = i



# # # check number is perfect square or not:-

# # a = int(input("enter your first number :- "))
# # for i in range(1,a+1):
# #     if i * i == a:
# #         print("perfect")
# #         break

# # else:
# #     print("not")



# # # sum of digits :- 1028

# # a = int(input("enter an input:- "))
# # sum = 0

# # for i in str(a):
# #     sum = sum + int(i)
    
# # print(sum)


# # # armstrong number:-

# # a = int(input("enter an input:- "))

# # sum = 0

# # for i in str(a):
# #     pow = int(i) ** len(str(a))

# #     sum = sum + int(pow)

# # if sum == a:
# #     print("armstrong")

# # else:
# #     print("not")

# # # palindrome numbers

# # num = int(input("enter an input"))
# # rev = str(num)[::-1]

# # if int(rev) == num:
# #     print("palindrome")

# # else:
# #     print("not")

#     # vinh giang :- communication skills


# # a = int(input("enter your first number:- "))
# # b = int(input("enter your second number:- "))
# # hcf = 1

# # for i in range(1,a+1):
# #     if a % i == 0 and b % i == 0:
# #         hcf = i

# # print(hcf)


# # a = int(input("enter your first number:- "))
# # b = int(input("enter your second number:- "))

# # if a > b :
# #     for i in range(a,0,-1):
       
# #        if (a * i)%b == 0:
# #            print(f"lcm :- {a * i}")

# # else:
# #     for i in range(b,0,-1):
# #         if (b*i)%a == 0:
# #             print(f"lcm :- {b * i}")


# # n = int(input("enter your input in digits:- "))
# # sum = 0

# # for i in str(n):
# #     sum = sum + int(i)

# # print(sum)



# # a = int(input("enter your first number :- "))
# # b = int(input("enter your second number :- "))
# # hcf = 1
# # lcm = 1

# # for i in range(1,a+1):
# #     if a % i == 0 and b % i == 0:
# #         hcf = i
# #         lcm = i * a // 2 
        

# # print(lcm)



# # Q1. Sum of Digits... of Multiples of 7
# #
# # Take an integer N as input and calculate the sum of all
# # numbers from 1 to N that are divisible by 7.
# #
# # Example:
# # Input: 30
# # Output: 70
# # (Explanation: 7 + 14 + 21 + 28 = 70)


# n = int(input("enter range of loop:- "))
# sum = 0

# for i in range(1,n+1):
#     if i % 7 == 0:
#         sum = sum + i

# print(sum)



# """
# # Q2. Count Uppercase and Lowercase Letters
# #
# # Take a string as input and count how many uppercase letters
# # and how many lowercase letters are present in it.
# # Ignore spaces, digits and special characters. 
# # (Do not use isupper() / islower() or any string functions)
# #
# # Example:
# # Input: "Hello World 2026!"
# # Output:
# # Uppercase letters: 2  (H, W)
# # Lowercase letters: 8  (e, l, l, o, o, r, l, d)
# """


# text = input("enter your text:- ")

# Uletters = 0
# Lletters = 0

# for i in text:
#     if i >= "a" and i <= "z":
#         Lletters = Lletters + 1

#     elif i >= "A" and i <= "Z":
#         Uletters += 1

# print(f"Lowercase letters are {Lletters}")
# print(f"Uppercase letters are {Uletters}")


# """
# # Q3. Count Consonants in a String
# #
# # Take a string as input and count how many consonants are present.
# # Count only alphabets (a-z, A-Z) that are NOT vowels.
# # Ignore spaces, digits and special characters.
# #
# # Example:
# # Input: "Python 3!"
# # Output:
# # Total consonants: 5  (P, y, t, h, n)
# """


# text = input("enter your text :- ")
# count = 0

# for i in text:
#     if (i >= "a" and i <= "z") or (i >= "A" and i <= "Z"):
#         if i not in "aeiouAEIOU":
#             count += 1

# print(count)




# """
# # Q4. Count Digits in a String
# #
# # Take a string as input and count how many digit characters (0-9)
# # are present in it.
# # Ignore letters, spaces and special characters.
# # (Do not use isdigit() or any string functions)
# #
# # Example:
# # Input: "Room 405, Floor 12"
# # Output:
# # Total digits: 5  (4, 0, 5, 1, 2)
# """


# text = input("enter your text:- ")

# count = 0

# for i in text:
#     if (i) >= "0" and (i) <= "9":
#         count += 1

# print(f"Total digits: {count}")



# # Q5. Sum of Even Numbers Not Divisible by 4
# #
# # Take an integer N as input and calculate the sum of all even
# # numbers from 1 to N that are NOT divisible by 4.
# #
# # Example:
# # Input: 12
# # Output: 18
# # (Explanation: 2 + 6 + 10 = 18)



# n = int(input("enter range of numbers:- "))
# sum = 0

# for i in range(1,n+1):
#     if i % 2 == 0 and i % 4 != 0:
#         sum += i

# print(f"Sum of Even Numbers that are Not Divisible by 4 : {sum}")


