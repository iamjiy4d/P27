# 1st approach of solving palindromic questions:- 

# a = [10,20,30,40,30,20,10]
# b = []

# for i in range(len(a)-1,-1,-1):
#     b.append(a[i])

# if a == b:
#     print("palindromic list")

# else:
#     print("not a palindromic list")

# 2nd approach:-

# a = [10,20,30,40,30,20,10]
# check = True
    
# for i in range(len(a)-1,-1,-1):
#     if a[i] != a[len(a)-1-i]:
#         check = False
#         break
# if check:
#     print("palindromic")
# else:
#     print("not")
