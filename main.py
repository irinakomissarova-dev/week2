# Goal
# Help the user decide whether they have saved enough for a 3200-euro iPhone.

# START
# ASK how much money the user has, in whole euros.
# STORE the answer as an integer in money.
# IF money is less than 1000
#     DISPLAY "It is still too early to buy a new phone."
# ELSE IF money is less than 2000
#     DISPLAY "You should save a little more."
# ELSE IF money is less than 3200
#     DISPLAY "You are almost there."
# ELSE
#     DISPLAY "Congratulations! You have saved enough to buy the new iPhone."
# END

money = int(input("How much money do you have in whole euros? "))

if money < 1000:
    print("It is still too early to buy a new phone.")
elif money < 2000:
    print("You should save a little more.")
elif money < 3200:
    print("You are almost there.")
else:
    print("Congratulations! You have saved enough to buy the new iPhone.")
