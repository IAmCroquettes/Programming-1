
# - Task 1 - #
def start():
    print("You are in a dark forest. You see two paths.")
    choice = input("Do you go 'left' or 'right'? ")
    if choice =="left":
        left()
    elif choice=="right":
        right()
    else:
        print("Invalid choice.")

def left():
    print("You walk down the left path and find a river.")
    choice = input("Do you 'swim' across or 'follow' the river bank? ")
    if choice == 'swim':
        print("You are tired from swimming and rest. You win!")
    elif choice == 'follow':
        print("You follow the river bank and find a hidden cave. You win!")
    else:
        print("Invalid choice. You are lost.")

def right():
    print("You walk down the right path and encounter a sleeping bear.")
    choice = input("Do you 'tiptoe' past or 'run' away? ")
    if choice == 'tiptoe':
        print("You successfully sneak past the bear. You win!")
    elif choice == 'run':
        print("You trip while running and the bear wakes up. You lose.")
    else:
        print("Invalid choice. You are lost.")

# start()

# - Task 2 - #

# player_score = 0 
# def add_points(score):
#     score += 10
#     print(f"[Inside Function] Score is now: {score}")
#     return score
# # --- Main Program ---
# print(f"[Outside] Player score is: {player_score}")
# print(f"[Outside] Player score is: {add_points(player_score)}")



# - Test with assert - #
# assert test the function and tells you if/where an error occurs #
"""
1. Test freezing point: 0C should be 32F.
2. Test boiling point: 100C should be 212F.
3. Test room temperature: 25C should be 77F.
"""

# def celsius_fahrenheit(temp):
#     temp=(temp*1.8)+32
#     return temp

# assert celsius_fahrenheit(0) == 32
# assert celsius_fahrenheit(100) == 212
# assert celsius_fahrenheit(25) == 77
# print("All tests passed successfully!")


# - Challenge - #

def calculate_factorial(n):
    total = 1 # just chabged this from 0 to 1, not hard
    for i in range(1, n + 1):
        total = total * i 
    return total
result = calculate_factorial(5)
print(f"5! is {result}") 