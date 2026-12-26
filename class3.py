# type casting and type conversion

# 1) int
# 2) str
# 3) float
# 4) bool

# str to int
# a = "12" 
# print (type(a))
# a = int(a)
# print (type(a))

# str to float
# name = "22.56"
# print(type(name))
# name = int(name) - gives value error

# name = float(name)
# print(type(name))

# float to int 

# k = 12.3
# print(type(k))
# k = int(k)
# print(type(k))


#  note - every data type can be convrted into str 

a = 12.45
b = 0
c = 0.0
d = "hello"
e = ""
f = None

print (bool(a)) 
print (bool(b))
print (bool(c))
print (bool(d))
print (bool(e))
print (bool(f))

# bool - false value
# 1)0
# 2)0.0
# 3)false
# 4)""
# 5)[]
# 6)()
# 7){}
# 8)none

# note - rest of all value exist is true value


# outputs

age = 20 

name = "Jiyad"

# 1st way of using variables inside a statement
print ("hello",name,"your age is",age )

# 2nd way -  we can use a formatted string
print(f"hello {name} your age is {age}")

# inputs 

age = int(input("what is your age ? :- "))

print (f"how r u your age is {age}")



