
# Challenge 1: Student Result Management
# Ek Python program banao jo student ke 3 subjects ke marks input le:
# - Physics
# - Chemistry
# - Maths
# Conditions:
# 1. Agar kisi bhi subject mein marks 0 se kam ya 100 se zyada hain → Invalid Marks.
# 2. Agar kisi bhi subject mein 33 se kam marks hain → Fail.
# 3. Agar teeno subjects mein 33 ya usse zyada hain, toh total percentage calculate karo.
# 4. Percentage ke according grade do:
# Percentage	Grade
# 90–100	A+
# 80–89	A
# 70–79	B
# 60–69	C
# 45–59	D
# Below 45	E



# name = input("enter the name of student: ")
# physics = float(input("physics marks: "))
# chemistry = float(input("chemistry marks: "))
# maths = float(input("maths marks: "))
# total = physics + chemistry + maths
# prnt = (total / 300) * 100

# if physics < 0 or physics > 100 or chemistry < 0 or chemistry > 100 or maths < 0 or maths > 100:
#     print("invalid marks ")

# else:
#     if physics < 33 or chemistry < 33 or 33 > maths:
#         print(f"student name: {name}")
#         print("Result Fail")
#         print("Reason: ")

#         if physics < 33:
#             print("physics marks are below 33")

#         if chemistry < 33:
#             print("chemistry marks are below 33")

#         if maths < 33 :
#             print("maths marks are below 33")

#     else:
#         print(f"student name: {name}")
#         print(f"total marks: {total} out of 300")
#         print(f"percentage: {prnt:.2f}%")

#         if 100 >= prnt >= 90:
#             print("Grade A+")
#             print("Result pass")

#         elif 90 > prnt >= 80:
#             print("Grade A")
#             print("Result pass")

#         elif 80 > prnt >= 70:
#             print("Grade B")
#             print("Result pass")

#         elif 70 > prnt >= 60:
#             print("Grade C")
#             print("Result pass")

#         elif 60 > prnt >= 45:
#             print("Grade D")
#             print("Result pass")

#         else:
#             print("Grade E")
#             print("Result pass")






# percent = float(input("enter percentage:-"))
# experience = float(input("enter years of experience:- "))
# score = float(input("enter technical score (0 - 100):- "))

# if percent >= 60.0:
#     if experience >= 2 and 100 >= score >= 60.0:
#         print("you are selected")

#     elif  experience < 2 and 100 >= score >= 80.0:
#         print("you are selected")

#     else:
#         print("you are not selected")

# else:
#     print("you are not selected")


# sum of odd numbers

# n = int(input("enter an input:- "))

# sum = 0

# for i in range(1,n+1):
#     if i % 2 != 0:
#         sum += i

# print(sum)

# Q6. Count Vowels in a String
#
# Take a string as input 
# and count how many vowels (a, e, i, o, u) are present in it.
# Check both lowercase and uppercase 
# vowels without using any string functions.
#
# Example:
# Input: "AbhiSHEK"
# Output:
# Total vowels: 3  (A, i, E)


# string = input("enter string:- ")

# count = 0

# for i in string:
#     if i in "aeiouAEIOU":
#         count += 1

# print(f"total vowels: {count}")


# for i in range (1,6):
#     if i == 5:
#         print("yes")




# Q7. Count Occurrences of a Character in a String
#
# Take a string and a target 
# character as input from the user.
# Count how many 
# times that character appears in the string using a loop.
#
# Example:
# Enter string: banana
# Enter character to search: a
# Output:
# 'a' appears 3 times


# text = input("enter your text :- ").lower()
# ch = input("enter your char:- ").lower()
# count = 0

# for i in text:
#     if ch == i :
#         count += 1

# print(f"{ch} appears {count} times in your text")



# n = int(input("enter an input:- "))

# i = 1

# while i <= 10:
#     result = n * i

#     if result > 50:
#         break
#     print(f"{n}*{i}={result}")
#     i+=1

# n = input("enter string")
# count = 0
# i = 0
# while i < len(n):
#     if n[i] in "aeiouAEIOU":
#         count += 1
#     i += 1
# print(count)


# n = int(input("enter an input:- "))
# d = int(input("enter target:- "))
# count = 0

# while n > 0:
#     last = n % 10
#     if d == last:
#         count += 1

#     n //= 10

# print(count)