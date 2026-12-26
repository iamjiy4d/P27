# 1) take 3 int inputs from user and check and print the result
    #  all are equal
    #  any of two are equal
    #  no numbers are equal
    #   (use and or)


# a = int(input("enter first value - "))
# b = int(input("enter second value - "))
# c = int(input("enter third value - "))

# if a == b and b == c:
#     print("all numbers are equal")

# elif a == b or b == c or c == a:
#     print("any of two are equal")

# else :
#     print("no numbers are equal")    



# 2) accept the gender from the user as a char and print the respective message 
#    good morning sir - for m
#    good morning mam - for f




# gen = (input("enter your gender using char (m or f) - "))

# if gen == "m":
#     print("good morning sir")

# elif gen == "f":
#    print ("good morning mam")    



# 3) Extend the previous program and handle the wrong inputs.
#       Print Good Morning sir for input m or M & Good morning Maam for input F or f 
#       else print Wrong Input


# gen = (input("enter your gender using char (m or f , M or F) - "))

# if gen == "m" or gen == "M":
#     print("good morning sir")

# elif gen == "F" or gen == "F":
#     print ("good morning mam")    

# else:
    # print("good morning LGBTQ") 
   


#  2) Accept name and age from the user. Check if the user is a valid voter or not.
    #   Vaid - Hello Shery, You are a valid voter.
    #   Invalid - Sorry Shery, you can't cast the vote.
	# Part 2 - Print after how many years the user will be eligible
   

# age = int(input("enter age in integer - "))

# if age >= 18:
#     print("Vaid - Hello Shery, You are a valid voter.")

# elif age <= 18:
#     print(f"Invalid - Sorry Shery, you can't cast the vote. after {18 - age} years you are eligible to cast vote")



# #  Accept a year and check if it a leap year or not (google to find out what's a leap year)


# year = int(input("enter value in year - "))


# if (year % 100 != 0 and year % 4 == 0) or year % 400 == 0:
#      print("it is a leep year")

# else:
#      print(" it is not a leap year")     



# year = int(input("enter your year :- "))


# if (year % 100 != 0 and year % 4 == 0) or (year % 400 == 0):
#     print("its a leap year")

# else :
#     print("its not a leap year")


# 15) Accept an english alphabet from user and check if it is a consonent or a vowel;

# s = input("enter alphabets :- ")

# if s in "aeiouAEIOU"




# -> time based greeting
# take the hour (0 - 23) from the user and print a greeting

# | 5 to 11   | good morning
# | 12 to 16  | good afternoon    
# | 17 to 20  | good  evening
# | otherwise | good night
# | 


# time = int(input("tell your time(0 - 23) :- "))

# if time < 0 or time > 23:
#     print("invalid hour")

# elif time >= 5 and time <= 11:
#     print("good morning")

# elif time >= 12 and time <= 16:
#     print("good afternoon")

# elif time >= 17 and time <= 20:
#     print("good evening")

# else :
#     print("good night")



# a = int(input("enter first value :- "))
# b = int(input("enter second value :- "))
# c = int(input("enter third value :- "))


# if a == b == c:
#     print("all are equal")

# elif a == b or b == c or c == a:
#     print("any of 2 are equal")

# elif a > b and a > c:
#     print(f"{a} is largest")

# elif b > a and b > c:
#     print(f"{b} is largest")

# else:
#     print(f"{c} is largest")




    