# Q1. Print all elements of a list using a loop.
# Input:  [10, 20, 30, 40]
# Output: 10 20 30 40

a = [10,20,30,40]

for i in a:
    print(i,end=" ")

# Q2. Find the sum of all elements without using sum().
# Input:  [1, 2, 3, 4, 5]
# Output: 15

a = [1,2,3,4,5]

total = 0 

for i in a:
    total += i
print(total)

# Q3. Count even and odd numbers in a list.
# Input:  [1, 2, 3, 4, 5, 6]
# Output: Even = 3, Odd = 3

a = [1,2,3,4,5,6]

even = 0
odd = 0

for i in a:
    if i % 2 == 0:
        even += 1

    else:
        odd += 1

print(f"even = {even}")
print(f"odd = {odd}")


# Q4. Find the largest element without using max().
# Input:  [12, 45, 23, 89, 10]
# Output: 89

a = [12,45,23,89,10]

largest = a[0]

for i in a:
    if largest < i:
        largest = i

print(largest)


# Q5. Find the smallest element without using min().
# Input:  [12, 45, 23, 89, 10]
# Output: 10

a = [12,45,23,89,10]

small = a[0]

for i in a:
    if small > i:
        small = i
print(small)


# Q6. Reverse a list without using slicing or reverse().
# Input:  [1, 2, 3, 4, 5]
# Output: [5, 4, 3, 2, 1]

# a = list(map(int,input("enter your digits:- ").split()))
# b = []
# for i in range(len(a)-1,-1,-1):
#         b.append(a[i])
# print(b)
        


# Q7. Count the occurrence of a given element without using count().
# Input:  [1, 2, 3, 2, 4, 2]
# Target: 2
# Output: 3

# a = list(map(int,input("enter your digits:- ").split()))
# b = int(input("enter your target num:- "))

# count = 0

# for i in a:
#     if i == b:
#         count += 1

# print(count)


# Q8. Separate even and odd numbers into two different lists.
# Input: [1, 2, 3, 4, 5, 6]

# Output:
# Even = [2, 4, 6]
# Odd = [1, 3, 5]

# a = list(map(int,input("enter your digit:- ").split()))

# even = []
# odd = []

# for i in a:
#     if i % 2 == 0:
#         even.append(i)

#     else:
#         odd.append(i)

# print(even)
# print(odd)


# Q9. Count positive, negative and zero elements.
# Input: [-2, 0, 5, -7, 8, 0, 3]

# Output:
# Positive = 3
# Negative = 2
# Zero = 2

# a = list(map(int,input("enter your digits:- ").split()))

# p = 0
# n = 0
# z = 0

# for i in a:
#     if i > 0:
#         p += 1

#     elif i < 0:
#         n += 1

#     else:
#         z += 1

# print(f"Positive = {p}")
# print(f"Negative = {n}")
# print(f"Zero = {z}")


# Q10. Check whether a list is a palindrome without slicing.
# Input:  [1, 2, 3, 2, 1]
# Output: Palindrome

# a = list(map(int,input("enter your digits:- ").split()))

# found = True

# for i in range(len(a)//2):
#     if a[i] != a[len(a)-1-i]:
#         found = False
#         break
# if found:
#     print("palindrome")

# if not found:
#     print("not")


# Q11. Find the second largest distinct element without using sort() or max().
# Input:  [10, 20, 40, 30, 40]
# Output: 30

# a = list(map(int,input("enter your digits:- ").split()))
# large = a[0]

# for i in a:
#     if large < i:
#         large = i
# second = None

# for i in a:
#     if i == large:
#         continue
#     if second is None or i > second:
#         second = i
# print(second)


# Q12. Find common elements between two lists without using set(). Avoid duplicates in the result.
# List 1: [1, 2, 3, 4, 5]
# List 2: [3, 4, 5, 6, 7]

# Output: [3, 4, 5]


# a = list(map(int,input("enter your first list:-").split()))
# b = list(map(int,input("enter your second list:-").split()))

# c = []

# for i in a:
#     for j in b:
#         if i == j and i not in c:
#             c.append(i)

# print(c)

