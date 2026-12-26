# Take an integer N as input and count how many numbers from 1 to N
# are divisible by both 3 and 5 (multiples of 15).

# Example:
# Input: 35
# Output: 2
# (Explanation: The numbers are 15 and 30. Total count = 2)


# n = int(input("enter an input:- "))
# count = 0

# for i in range(1,n+1):
#     if i % 3 == 0 and i % 5 == 0:
#         count += 1
#         print(i)
# print(count)



# Take an integer N as input and calculate the sum of all odd numbers
# from 1 to N.
# Example:
# Input: 10
# Output: 25
# (Explanation: 1 + 3 + 5 + 7 + 9 = 25)


# n = int(input("enter an input:- "))
# sum = 0

# for  i in range(1,n+1):
#     if i % 2 != 0:
#         sum += i

# print(sum)



# Take a string as input and count how many vowels (a, e, i, o, u)
# are present in it.
# Check both lowercase and uppercase vowels without using any
# string functions.

# Example:
# Input: "AbhiSHEK"
# Output:
# Total vowels: 3  (A, i, E)


# text = input("enter your text:- ")

# count = 0

# for i in text:
#     if i in "aeiouAEIOU":
#         count += 1

# print(count)



# Take a string and a target character as input from the user.
# Count how many times that character appears in the string using a loop.
# (Do not use any built-in functions)

# Example:
# Enter string: banana
# Enter character to search: a
# Output:
# 'a' appears 3 times



# text = input("enter your text:- ").lower()
# a = input("enter target:- ").lower()
# count = 0
# for i in text:
    
#     if i == a:
#         count += 1


# print(count)



# Take an integer N as input and calculate the sum of all
# numbers from 1 to N that are divisible by 7.

# Example:
# Input: 30
# Output: 70
# (Explanation: 7 + 14 + 21 + 28 = 70)


# n = int(input("enter an input:- "))
# sum = 0

# for i in range(1,n+1):
#     if i % 7 == 0:
#         sum += i

# print(sum)




# Take a string as input and count how many uppercase letters
# and how many lowercase letters are present in it.
# Ignore spaces, digits and special characters.
# (Do not use isupper() / islower() or any string functions)

# Example:
# Input: "Hello World 2026!"
# Output:
# Uppercase letters: 2  (H, W)
# Lowercase letters: 8  (e, l, l, o, o, r, l, d)


# text = input("enter your text:- ")
# Ucount = 0
# Lcount = 0

# for i in text:
#     if i >= "a" and i <= "z":
#         Lcount += 1

#     elif i >= "A" and i <= "Z":
#         Ucount += 1

# print(f"uppercase letters are:- {Ucount}")
# print(f"lowercase letters are:- {Lcount}")



# Take a string as input and count how many consonants are present.
# Count only alphabets (a-z, A-Z) that are NOT vowels.
# Ignore spaces, digits and special characters.

# Example:
# Input: "Python 3!"
# Output:
# Total consonants: 5  (P, y, t, h, n)



# text = input("enter your text:- ")
# count = 0

# for i in text:
#     if (i >= "a" and i <= "z") or (i >= "A" and i <= "Z"):
#         if i not in "aeiouAEIOU":
#             count += 1

# print(count)


# Take a string as input and count how many digit characters (0-9)
# are present in it.
# Ignore letters, spaces and special characters.
# (Do not use isdigit() or any string functions)

# Example:
# Input: "Room 405, Floor 12"
# Output:
# Total digits: 5  (4, 0, 5, 1, 2)



# text = input("enter your text:- ")
# count = 0

# for i in text:
#     if i >= "0" and i <= "9":
#         count += 1

# print(count)




# Take a string as input and calculate the sum of all the digit
# characters present in it.
# Ignore letters, spaces and special characters.

# Example:
# Input: "a1b2c3"
# Output: 6
# (Explanation: 1 + 2 + 3 = 6)


# text = input("enter your text:- ")
# sum = 0

# for i in text:
#     if i >= "0" and i <= "9":
#         sum += int(i)

# print(sum)




# Take a string as input and print the characters that are at
# even positions (position 0, 2, 4, ...).
# Use a counter variable to keep track of the position.
# (Do not use slicing like text[::2])

# Example:
# Input: "PYTHON"
# Output: P T O


# text = input("enter your text:- ")

# count = 0 

# for i in text:
#     count += 1

#     if count % 2 == 0:
#         print(i)



# Take a sentence as input and count how many words it contains.
# Assume words are separated by a single space.
# (Do not use split() or any string functions)

# Example:
# Input: "I love Python programming"
# Output: 4
# (Hint: think about how the number of spaces relates to the number of words)


# text = input("enter your text:- ")
# count = 0

# for i in text:
#     if i == " ":
#         count += 1

# if text == "":
#     print("no words found ")

# else:
#     print(f"total words:- {count + 1}")






# Take an integer N as input and calculate the sum of all even
# numbers from 1 to N that are NOT divisible by 4.

# Example:
# Input: 12
# Output: 18
# (Explanation: 2 + 6 + 10 = 18)


# n = int(input("enter your input:- "))
# sum = 0

# for i in range(1,n+1):
#     if i % 2 == 0 and i % 4 != 0:
#         sum += i

# print(sum)




# Take a string as input and count how many special characters
# are present in it.
# A special character is anything that is NOT a letter (a-z, A-Z),
# NOT a digit (0-9) and NOT a space.

# Example:
# Input: "Hi! Call me @ 9am #today"
# Output:
# Total special characters: 3  (!, @, #)


# text = input("enter your string:- ")
# count = 0

# for i in text:
#     if not ("a" <= i <= "z" or "A" <= i <= "Z" or "0" <= i <= "9" or i == " "):
#         count += 1

# print(count)




# Take an integer N as input and calculate the sum of the squares
# of all even numbers from 1 to N.

# Example:
# Input: 6
# Output: 56
# (Explanation: 2*2 + 4*4 + 6*6 = 4 + 16 + 36 = 56)


# n = int(input("enter your input:- "))
# sum = 0

# for i in range(1,n+1):
#     if i % 2 == 0:
#         sum += i*i

# print(sum)


# Take an integer N as input and calculate the product of all
# odd numbers from 1 to N.

# Example:
# Input: 7
# Output: 105
# (Explanation: 1 * 3 * 5 * 7 = 105)


# n = int(input("enter your input:- "))
# product = 1

# for i in range(1,n+1):
#     if i % 2 != 0:
#         product *= i

# print(product)


# Take a string as input and count how many vowels and how many
# consonants are present in it.
# Count only alphabets. Ignore spaces, digits and special characters.

# Example:
# Input: "Hello World"
# Output:
# Vowels: 3  (e, o, o)
# Consonants: 7  (H, l, l, W, r, l, d)



# text = input("enter your text:- ")
# vowel = 0
# consonants = 0

# for i in text:
#     if (i >= "a" and i <= "z") or (i >= "A" and i <= "Z"):
#         if i in "aeiouAEIOU":
#             vowel += 1

#         elif i not in "aeiouAEIOU":
#             consonants += 1

# print(f"vowels are : {vowel}")
# print(f"consonants are : {consonants}")


