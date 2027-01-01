# # Q1. Print all elements of a list using a loop.
# # Input:  [10, 20, 30, 40]
# # Output: 10 20 30 40

# a = [10,20,30,40]

# for i in a:
#     print(i,end=" ")

# # Q2. Find the sum of all elements without using sum().
# # Input:  [1, 2, 3, 4, 5]
# # Output: 15

# a = [1,2,3,4,5]

# total = 0 

# for i in a:
#     total += i
# print(total)

# # Q3. Count even and odd numbers in a list.
# # Input:  [1, 2, 3, 4, 5, 6]
# # Output: Even = 3, Odd = 3

# a = [1,2,3,4,5,6]

# even = 0
# odd = 0

# for i in a:
#     if i % 2 == 0:
#         even += 1

#     else:
#         odd += 1

# print(f"even = {even}")
# print(f"odd = {odd}")


# # Q4. Find the largest element without using max().
# # Input:  [12, 45, 23, 89, 10]
# # Output: 89

# a = [12,45,23,89,10]

# largest = a[0]

# for i in a:
#     if largest < i:
#         largest = i

# print(largest)


# # Q5. Find the smallest element without using min().
# # Input:  [12, 45, 23, 89, 10]
# # Output: 10

# a = [12,45,23,89,10]

# small = a[0]

# for i in a:
#     if small > i:
#         small = i
# print(small)


# # Q6. Reverse a list without using slicing or reverse().
# # Input:  [1, 2, 3, 4, 5]
# # Output: [5, 4, 3, 2, 1]

# a = list(map(int,input("enter your digits:- ").split()))
# b = []
# for i in range(len(a)-1,-1,-1):
#         b.append(a[i])
# print(b)
        


# # Q7. Count the occurrence of a given element without using count().
# # Input:  [1, 2, 3, 2, 4, 2]
# # Target: 2
# # Output: 3

# a = list(map(int,input("enter your digits:- ").split()))
# b = int(input("enter your target num:- "))

# count = 0

# for i in a:
#     if i == b:
#         count += 1

# print(count)


# # Q8. Separate even and odd numbers into two different lists.
# # Input: [1, 2, 3, 4, 5, 6]

# # Output:
# # Even = [2, 4, 6]
# # Odd = [1, 3, 5]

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


# # Q9. Count positive, negative and zero elements.
# # Input: [-2, 0, 5, -7, 8, 0, 3]

# # Output:
# # Positive = 3
# # Negative = 2
# # Zero = 2

# a = list(map(int,input("enter your digits:- ").split()))

# positive = 0
# negative = 0
# zero = 0

# for i in a:
#     if i > 0:
#         positive += 1

#     elif i < 0:
#         negative += 1

#     else:
#         zero += 1

# print(f"Positive = {positive}")
# print(f"Negative = {negative}")
# print(f"Zero = {zero}")


# # Q10. Check whether a list is a palindrome without slicing.
# # Input:  [1, 2, 3, 2, 1]
# # Output: Palindrome

# a = list(map(int,input("enter your digits:- ").split()))

# found = True

# for i in range(len(a)//2):
#     if a[i] != a[len(a)-1-i]:
#         found = False
#         break
# if found:
#     print("palindromic list")

# if not found:
#     print("not a palindrome")


# # Q11. Find the second largest distinct element without using sort() or max().
# # Input:  [10, 20, 40, 30, 40]
# # Output: 30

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


# # Q12. Find common elements between two lists without using set(). Avoid duplicates in the result.
# # List 1: [1, 2, 3, 4, 5]
# # List 2: [3, 4, 5, 6, 7]

# # Output: [3, 4, 5]


# a = list(map(int,input("enter your first list:-").split()))
# b = list(map(int,input("enter your second list:-").split()))

# c = []

# for i in a:
#     for j in b:
#         if i == j and i not in c:
#             c.append(i)

# print(c)

# Q13. Find all indices of a given element in a list.
# Input:  [10, 20, 30, 20, 40, 20], target = 20
# Output: [1, 3, 5]

# a = list(map(int,input("enter your numbers:- ").split()))
# b = int(input("enter your target input:- "))
# c = []
# for i in range(len(a)-1):
#     if a[i] == b:
#         c.append(i)

# print(c)


# Q14. Find the cumulative sum of a list.
# Input:  [1, 2, 3, 4, 5]
# Output: [1, 3, 6, 10, 15]

a = list(map(int,input("enter your numbers:- ").split()))

sum = 0

b = []

for i in a:
    sum += i
    b.append(sum)

print(b)


#Q15. Check whether a list is sorted in ascending order.
# Equal adjacent elements are allowed.
# Input:  [10, 20, 30, 40, 50]
# Output: Sorted


a = []
found = True

for i in range(len(a)-1):
    if a[i] > a[i+1]:
        found = False
        break

if found:
    print("sorted")
else:
    print("not")


# Q16. Move all zeros to the end of the list
# without changing the order of non-zero elements.
# Input:  [0, 1, 0, 3, 12, 0, 5]
# Output: [1, 3, 12, 5, 0, 0, 0]

a = list(map(int,input("enter your numbers:- ").split()))
count = 0
b = []

for i in a:
    if i == 0:
        count += 1

    else:
        b.append(i)

for i in range(count):
    b.append(0)
print(b)


# Q17. Find the first non-repeating element in a list.
# Input:  [4, 5, 1, 2, 1, 4, 5, 7]
# Output: 2

a = list(map(int,input("enter your numbers:- ").split()))

for i in a:
    count = 0
    for j in a:
        if i == j:
            count +=1

    if count == 1:
        print(i)
        break


# Q18. Find the frequency of every distinct element.
# Input: [1, 2, 2, 3, 3, 3, 4]
# Output:
# 1 -> 1
# 2 -> 2
# 3 -> 3
# 4 -> 1


a = list(map(int,input("enter your numbers:- ").split()))
seen = []

for i in a:
    count = 0
    if i in seen:
        continue
    for j in a:
        if i == j:
            count += 1

    print(f"{i} -> {count}")
    seen.append(i)


# Q19. Find all prime numbers present in a list.
# Input:  [1, 2, 4, 5, 7, 8, 11, 15]
# Output: [2, 5, 7, 11]

a = list(map(int,input("enter your numbers:- ").split()))
result = []

for i in a:
    count = 0

    for j in range(1,i+1):
        if i % j == 0:
            count += 1

    if count == 2:
        result.append(i)

print(result)




# Q20. Left rotate a list by K positions.
# Input:  [1, 2, 3, 4, 5], K = 2
# Output: [3, 4, 5, 1, 2]

a = list(map(int,input("enter your numbers:- ").split()))
result = []
b = int(input("enter the position:- "))

for i in range(b,len(a)):    
    result.append(a[i])
for j in range(0,b):
    result.append(a[j])

        
print(result)






    
