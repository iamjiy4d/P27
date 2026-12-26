# while loop :- it used in condition based question or when we don't know how many times loop will execute:- 

# a = 0 
# while a < 100:
#     a = a + 1
#     print(a)


# # separate digit:-

# n = int(input("enter an input:- "))
# # sum = 0

# while n > 0:
#      last = n % 10 
#      print(last)
#      n = n // 10

# print(sum)


# sum of digits:- 

n = int(input("enter an input:- "))
sum = 0

while n > 0:
    # n = n % 10 
    sum = sum + n % 10
    n = n // 10

print(sum)



# reverse and check whether it is palindrome or not

n = int(input("enter an input:- "))
m = n
rev = 0

while n > 0:
    lastDigit = n % 10
    rev = rev * 10 + lastDigit
    n = n // 10

print(rev)

if rev == m:
    print("palindrome")

else :
    print("not palindrome")

# approach 2:- 

# n = int(input("enter :- "))

# m = str(n)

# print(m[::-1])

# if m == m[::-1]:
#     print("palindrome")

# else:
#     print("not")






