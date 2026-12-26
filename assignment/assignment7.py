# # **Q1.Weekly Attendance Analysis**
# # An institution records the attendance status of a student for **7 consecutive days**. The status is entered as P for Present and A for Absent.
# # Write a program to determine the **total number of days the student was present and absent**.

# p_count = 0
# a_count = 0

# for i in range(1,8):
#     a = input(f" enter status of day {i} in P or A:- ").lower()
#     if a == "p":
#         p_count = p_count + 1

#     elif a == "a" :
#         a_count = a_count + 1

# print(f"present: {p_count} days ")
# print(f"absent: {a_count} days ")


# # **Q2. Product Quality Inspection**
# # A factory inspects **10 products**. For each product, enter 1 if it passes inspection and 0 if it fails.
# # Determine the **number of products that passed and failed** the inspection.


# pass_count = 0
# fail_count = 0

# for i in range(1,11):
#     a = int(input(f"tell {i} product is pass or fail in 1 or 0 respectively :- "))

#     if a == 1:
#         pass_count += 1

#     elif a == 0 :
#         fail_count += 1

# print(f"passed: {pass_count} products")
# print(f"failed: {fail_count} products")



# # **Q3. Monthly Savings Analysis**
# # A person records the amount saved on **7 different days**.
# # Write a program to calculate the **total savings** and determine how many days the savings were **greater than ₹500**.


# count = 0
# sum = 0

# for i in range(1,8):
#     a = int(input(f"tell your day {i} saving in int :- "))

#     sum = sum + a

#     if a > 500:
#         count += 1

# print(f"total saving :- {sum}")
# print(f"total days of saving more than 500  :- {count}")


# # **Q4. Electricity Consumption**
# # A household records its electricity consumption for **7 days**.
# # Write a program to calculate the **total units consumed** and count how many days the consumption was **more than 10 units**.


# sum = 0
# count = 0

# for i in range(1,8):
#     a = int(input(f"tell your day {i} unit consumption:- "))

#     sum += a

#     if a > 10:
#         count += 1

# print(f"total consumption of 7 days: {sum} units")
# print(f"total days of consumption more than 10 units: {count} days")



# # **Q5. Attendance Eligibility**
# # A student has **10 classes**. For every class, enter P for Present and A for Absent.
# # Calculate the student’s **attendance percentage** and display whether the student has **75% or more attendance**.


# Pcount = 0
# Acount = 0


# for i in range(1,11):
#     a = input(f"enter status of class {i} in P or A:- ").lower()

#     if a == "p":
#         Pcount += 1    

#     elif a == "a":
#         Acount += 1

# percentage = (Pcount/10)*100
# print(f"Attendence:{percentage:.2f}%")

# if percentage >= 75 :
#     print ("eligible")
# else :
#     print("not eligible")