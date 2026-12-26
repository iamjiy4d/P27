# for taking input of int data type
a = int(input ("enter first value = "))

# for takin input of operator
op = input("enter operator = ")

b = int(input("enter the second value = "))

# conditional statement
if op == '+':
   
    # print("sum =" , (a+b) )
      print ("the value of ", a , "+ " ,b, "is: ", (a+b))
  
elif op == '-':
    # print ("difference = ", (a-b))
      print ("the value of ", a , " - " ,b, "is: ", (a-b))   

elif op == '*':
    # print("multiply",(a*b)) 
      print ("the value of ", a , " * " ,b, "is: ", (a*b))   

elif op == '/':
    if b != 0:
    # print("div",(a/b))
        print("the value of ", a , " / " ,b, "is: ", (a/b))

    else :
        print ("b should be not = 0")
        
else :
        print("invalid input")



