#Q1. Write a function greet(name) that returns a greeting for the given name.

# def greet(name):
#     print(f"hello {name} , How are you?")
# greet(input("enter your name:- "))

#Q2. Write a function is_even(number) that returns 
# True if the number is even and False otherwise.

def is_even(number):
    is_even = True
    if number % 2 == 0:
        print(is_even)
    else:
        print(not is_even)
is_even(int(input("enter your number:- ")))

#Q1. Write a function largest(a, b, c) that
#returns the largest of three numbers without using max().

def largest(a,b,c):
    if a > b and a > c:
        print(a)
    elif b > a and b > c:
        print(b)
    else:
        print(c)

largest(40,50,30)


# Q4.Write a function count_vowels(text) that returns the number of vowels in a string.
# It should count both uppercase and lowercase letters.

def count_vowels(text):
    vowel = 0

    for i in text:
        if i in "aeiouAEIOU":
            vowel += 1
    print(vowel)

count_vowels(input("enter your text:- "))


#Q5. Write a function `remove_duplicates(items)` 
# that returns a new list without duplicates, keeping the original order.

def remove_duplicates(item):
    result = []
    for i in item:
        if i not in result:
            result.append(i)
    print(result)

remove_duplicates([1,2,2,3,4,4,5])


# Write a function `word_frequency(sentence)`
# that returns a dictionary showing how many times each word appears.
# Ignore capitalization, and assume there's no punctuation.


#Q3. Write a function factorial(n) that returns 
# the factorial of a non-negative integer using a loop.

def factorial(n):
    fact = 1

    for i in range(1,n+1):
        fact *= i

    print(fact)

factorial(int(input("enter your number:- ")))




