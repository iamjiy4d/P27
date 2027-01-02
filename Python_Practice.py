"""Jiyad's three-day Python practice | Python 3 | No extra packages

1. Open this file in VS Code. Start with DAY = 1.
2. Replace each pass under today's questions with your own code.
   Keep the function names. Use return to send back the answer.
   The checker supplies the inputs, so do not call input() or print().
3. Save and choose Run Python File. The terminal shows the first
   failing case for each attempt. Change DAY to 2 or 3 when ready.

Day 3 is the coding section of the mock. Set your own timer.
"""

DAY = 3


# ----------------------------- DAY 1 -----------------------------

# A1. Return the largest of three integers without using max().
# largest(50, 50, 30) -> 50
def largest(a, b, c):
#     # if a == b == c:
#     #     print("all are equal")
#     # elif a == b or b == c or a == c:
#     #     print("any two are equal")
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c
largest(10,10,20)


# A2. Return the sum of the digits of an integer. Ignore the sign.
# Use arithmetic, without converting to a string.
# digit_sum(-503) -> 8
def digit_sum(n):
    n = abs(n)
    sum = 0
    while n > 0:
        last = n % 10
        sum += last
        n //= 10
    return sum


# A3. Count English vowels (a, e, i, o, u) in either case.
# count_vowels("OpenAI") -> 4
def count_vowels(text):
    count = 0
    for i in text:
        if i in "aeiouAEIOU":
            count += 1

    return count

    


# ----------------------------- DAY 2 -----------------------------

# B1. Return n factorial using a loop. You will receive n >= 0.
# factorial(5) -> 120
def factorial(n):
    fact = 1
    for i in range(1,n+1):
        fact *= i
    return fact


# B2. Reverse an integer using arithmetic and preserve its sign.
# reverse_number(-120) -> -21
def reverse_number(n):
    
    sign = 1
    rev = 0
    if n < 0:
        sign = -1
    n = abs(n)

    while n > 0:
        last = n % 10
        rev = rev * 10 + last
        n //= 10

    reverse = rev * sign
    return reverse



# B3. Return True if n is prime and False otherwise.
# is_prime(1) -> False, is_prime(2) -> True
def is_prime(n):
    count = 0
    for i in range(1,n+1):
        if n % i == 0:
            count += 1

    if count == 2:
        return True
    else:
        return False


# ------------------------- DAY 3 | MOCK --------------------------

# Q11. Count the even digits in an integer. Ignore the sign.
# The integer 0 has one even digit. Use arithmetic only.
# count_even_digits(-2047) -> 3
def count_even_digits(n):
    n = abs(n)
    count = 0
    if n == 0:
        count = 1
    while n > 0:
        last = n % 10
        if last % 2 == 0:
            count += 1
        n //= 10
    return count


# Q12. Count words without split(). A word is a continuous group
# of non-space characters. Only ordinary spaces separate words.
# count_words("  code  every day ") -> 3
def count_words(text):
    count = 0
    found = False
    for i in text:
        if i == " ":
            found = False
        elif found == False:
            count += 1
            found = True
    return count 


# Q13. For n >= 0, return True if the sum of the digits raised
# individually to the number of digits equals n. Otherwise return False.
# is_armstrong(153) -> True because 1**3 + 5**3 + 3**3 == 153.
def is_armstrong(n):
    n = abs(n)
    m = n
    total = 0
    power = len(str(n))
    if n == 0:
        return True
    while n > 0:
        last = n % 10
        total += last ** power
        n //= 10
    if total == m:
        return True
    else:
        return False



# ====================== STOP EDITING HERE ========================
# Below is the automatic checker. Only the functions above are practice.
# This checks sample results, so review any method restrictions yourself.

def check_practice(day):
    from contextlib import redirect_stdout
    from io import StringIO

    exercises = {
        1: (
            ("A1", largest, [
                ((40, 50, 30), 50), ((50, 50, 30), 50), ((2, 3, 3), 3),
                ((-12, -9, -5), -5), ((1, 1, 1), 1), ((8, 0, 1), 8)]),
            ("A2", digit_sum, [
                ((123,), 6), ((-503,), 8), ((0,), 0),
                ((9009,), 18), ((-7,), 7), ((100,), 1)]),
            ("A3", count_vowels, [
                (("OpenAI",), 4), (("",), 0), (("sky",), 0),
                (("AEIOU",), 5), (("Jiyad 25!",), 2), (("aA eE",), 4)]),
        ),
        2: (
            ("B1", factorial, [
                ((5,), 120), ((0,), 1), ((1,), 1),
                ((3,), 6), ((7,), 5040), ((10,), 3628800)]),
            ("B2", reverse_number, [
                ((123,), 321), ((-120,), -21), ((0,), 0),
                ((1000,), 1), ((-7,), -7), ((-4082,), -2804)]),
            ("B3", is_prime, [
                ((7,), True), ((9,), False), ((1,), False), ((2,), True),
                ((-3,), False), ((0,), False), ((49,), False), ((97,), True)]),
        ),
        3: (
            ("Q11", count_even_digits, [
                ((-2047,), 3), ((0,), 1), ((135,), 0), ((8000,), 4),
                ((-7,), 0), ((2468,), 4), ((101,), 1)]),
            ("Q12", count_words, [
                (("  code  every day ",), 3), (("",), 0), (("   ",), 0),
                (("Python",), 1), (("a b  c",), 3), (("go!  42",), 2)]),
            ("Q13", is_armstrong, [
                ((153,), True), ((123,), False), ((0,), True), ((9,), True),
                ((10,), False), ((1634,), True), ((9474,), True), ((9475,), False)]),
        ),
    }
    if day not in exercises:
        print("Set DAY to 1, 2 or 3 at the top of the file.")
        return

    print(f"\nDay {day} | Python practice\n")
    passed = 0
    for label, function, cases in exercises[day]:
        title = f"{label}  {function.__name__}"
        for args, expected in cases:
            example = function.__name__ + "(" + ", ".join(map(repr, args)) + ")"
            captured = StringIO()
            try:
                with redirect_stdout(captured):
                    actual = function(*args)
            except Exception as error:
                print(f"{title} | {example} raised {type(error).__name__}: {error}")
                break
            if captured.getvalue():
                print(f"{title} | {example} printed output. Return the answer without printing.")
                break
            if actual is None:
                print(f"{title} | {example} returned None. Replace pass or check your return.")
                break
            if type(actual) is not type(expected) or actual != expected:
                print(f"{title} | {example} should return {expected!r}, got {actual!r}.")
                break
        else:
            passed += 1
            print(f"{title} | PASS ({len(cases)} checks)")
    print(f"\n{passed}/3 functions passed all sample checks.")
    if passed == 3:
        print("Now explain one solution aloud and try an extra input of your own.")
    else:
        print("Edit the unfinished functions, save, and run again.")


if __name__ == "__main__":
    check_practice(DAY)
