# Q1. Weekly Rainfall 
# The weather of a city is recorded for 7 days. Enter R for a rainy day and N for a dry day.
# Write a program to find the total number of rainy days and dry days.
# Sample input: R N N R R N R
# Sample output: Rainy = 4, Dry = 3


rainy = 0
dry = 0

for i in range(1,8):
    a = input(f"enter the weather of day{i} in (R and N):- ").lower()

    if a == "r":
        rainy += 1

    elif a == "n":
        dry += 1

print(f"Rainy = {rainy}")
print(f"Dry = {dry}")



### Q2. Exam Result Check

# A teacher enters the marks of 10 students. A student who scores 40 or more passes.
# Write a program to find how many students passed and how many failed.
# **Sample input:** 35 78 40 22 90 55 39 41 60 28
# **Sample output:** Passed = 6, Failed = 4


passed = 0
failed = 0

for i in range(1,11):
    a = int(input(f"enter the marks of student no {i}:- "))

    if a >= 40:
        passed += 1

    elif a < 40:
        failed += 1
        
print(f"Passed student :- {passed}")
print(f"Failed student :- {failed}")



### Q3. Daily Steps Tracker

# A person records their steps for 7 days.
# Write a program to find:
# - The total steps
# - The lowest steps recorded in a day
# - The number of days with 6000 or more steps
# **Sample input:** 5000 7200 6100 3000 8000 6000 4500
# **Sample output:** Total = 39800, Lowest = 3000, Goal days = 4


total = 0
lowest = float("inf")
goal = 0

for i in range(1,8):
    a = int(input(f"enter your total steps of the day {i}:- "))
    total += a

    if a >= 6000:
        goal += 1

    if lowest > a:
        lowest = a

print(f"your total steps of 7 days :- {total}")
print(f"goal days :- {goal}")
print(f"your lowest steps of the 7 days :- {lowest}")



### Q4. Petrol Pump Sales

# At a petrol pump, the litres of petrol filled by each vehicle are entered.
# Entries continue until the user enters `-1`.
# Write a program to find:
# - The number of vehicles
# - The total litres of petrol sold
# - The number of vehicles that filled more than 20 litres
# **Sample input:** 10 25 30 5 20 -1
# **Sample output:** Vehicles = 5, Total = 90 litres, More than 20 litres = 2



count = 0
total = 0
higher = 0 

while True:
    a = int(input("enter the litres of petrol:- "))
    if a < 0:
        break
    count += 1
    total += a
    
    if a > 20 :
        higher += 1

print(f"vehicles:- {count}")
print(f"total {total} litres")
print(f"total vehicles consumed more than 20 ltrs petrol:- {higher}")



### Q5. Quiz Result

# A quiz has 10 questions. For each question, enter `C` for Correct or `W` for Wrong.
# Calculate the percentage and display whether the student passes (60% or more) or fails.
# **Sample input:** C W C C W C C C W C
# **Sample output:** Score = 70%, Pass

correct = 0
wrong = 0

for i in range(1,11):
    a  = input(f"enter 'C' for correct and 'W' for wrong for question no {i}:- ").lower()

    if a == "c":
        correct += 1

    elif a == "w":
        wrong += 1

percent = correct * 100 / 10
if percent >= 60:
    print(f"score = {percent}%, pass")
else:
    print(f"score = {percent}%, fail")


### Q6. Daily Water Intake Goal

# A person needs to drink 3000 ml of water in a day.
# Each time they drink, they enter the amount in ml. The loop continues until the total reaches 3000 ml or more.
# Write a program to find:
# - How many times they drank water
# - The total amount of water consumed
# - Print "Goal Achieved" at the end
# **Sample input:** 500 600 700 800 600
# **Sample output:** Times = 5, Total = 3200 ml, Goal Achieved


time = 0
total = 0

while total < 3000:
    a = int(input("enter the ml of you drank:- "))
    total += a
    time += 1


print(f"times = {time}")
print(f"total = {total} ml")
print("Goal achieved")





    
    

    

