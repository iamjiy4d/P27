# unit = int(input("enter consumed unit :- "))

# if unit < 0 :
#     print("invalid input")

# elif unit >= 0 and unit <= 100:
#     print(f"Total Electricity Bill: {unit * 3}rs")

# elif unit >= 101 and unit <= 200:
#     print(f"Total Electricity Bill: {unit * 5}rs")

# elif unit >= 201 and unit <= 300:
#     print(f"Total Electricity Bill: {unit * 7}rs")

# else :#unit < 300 
#     print(f"Total Electricity Bill: {unit * 10}rs")





# Challenge 1: Student Result Management
# Ek Python program banao jo student ke 3 subjects ke marks input le:
# - Physics
# - Chemistry
# - Maths
# Conditions:
# 1. Agar kisi bhi subject mein marks 0 se kam ya 100 se zyada hain → Invalid Marks.
# 2. Agar kisi bhi subject mein 33 se kam marks hain → Fail.
# 3. Agar teeno subjects mein 33 ya usse zyada hain, toh total percentage calculate karo.
# 4. Percentage ke according grade do:
# Percentage	Grade
# 90–100	A+
# 80–89	A
# 70–79	B
# 60–69	C
# 45–59	D
# Below 45	E



# name = input("enter the name of student: ")
# physics = float(input("physics marks: "))
# chemistry = float(input("chemistry marks: "))
# maths = float(input("maths marks: "))
# total = physics + chemistry + maths
# prnt = (total / 300) * 100

# if physics < 0 or physics > 100 or chemistry < 0 or chemistry > 100 or maths < 0 or maths > 100:
#     print("invalid marks ")

# else:
#     if physics < 33 or chemistry < 33 or 33 > maths:
#         print(f"student name: {name}")
#         print("Result Fail")
#         print("Reason: ")

#         if physics < 33:
#             print("physics marks are below 33")

#         if chemistry < 33:
#             print("chemistry marks are below 33")

#         if maths < 33 :
#             print("maths marks are below 33")

#     else:
#         print(f"student name: {name}")
#         print(f"total marks: {total} out of 300")
#         print(f"percentage: {prnt:.2f}%")

#         if 100 >= prnt >= 90:
#             print("Grade A+")
#             print("Result pass")

#         elif 90 > prnt >= 80:
#             print("Grade A")
#             print("Result pass")

#         elif 80 > prnt >= 70:
#             print("Grade B")
#             print("Result pass")

#         elif 70 > prnt >= 60:
#             print("Grade C")
#             print("Result pass")

#         elif 60 > prnt >= 45:
#             print("Grade D")
#             print("Result pass")

#         else:
#             print("Grade E")
#             print("Result pass")

