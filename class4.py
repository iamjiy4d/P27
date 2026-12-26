# # operators

# a = 20
# b = 30

# # arithmatic operators

# # these operators are used btw numbers only

# # (+,-,*,/,//,%,**)

# print(a+b) 
# print(a-b)
# print(a*b)

# # basic div will always give you ans in float
# print(int(30/6))

# # // -> floor div will always give you ans in int 
# # this will automatically change your data type to integer
# print(30//6)

# # % -> this operator will gives you remainder
# print(26%5)

# # ** -> this operator is used for power calculations
# print(13**2)



# Q.1 -> take input of three numbers  - principle ,rate and time 
# calculate there simple interest
# also calculate the compound interset


p = int(input("enter principal amount :- "))

r = float(input("enter rate of interest :- "))

t = int(input("enter time in years :- "))

si =( p*r*t)/100
ci =(p*(1+(r/100))**t)-p

print(f"simple interst{si}")
print(f"compund interest is{ci:.2f}")
