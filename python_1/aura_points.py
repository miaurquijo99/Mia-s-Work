
"""
Project: My Daily Routine Program
Description: This program displays my daily routine
and uses an if-else statement to determine whether
it is a school day or a non-school day.
"""

import time

# Function to organize and display my daily routine
def run_my_day():

    # Variable to record the starting time
    start_time = time.time()

    print("===== MY DAILY ROUTINE =====")

    # Ask the user if today is a school day
    day = input("Is today a school day? (yes/no): ").lower()

    # Check the user's answer
    if day == "yes":

        print("\n===== MORNING ROUTINE =====")
        print("1. Wake up")
        print("2. Brush my teeth")
        print("3. Get dressed")
        print("4. Prepare for school")

        print("\n===== SCHOOL TIME =====")
        print("1. Attend classes")
        print("2. Listen to my teachers")
        print("3. Complete school activities")

    else:

        print("\n===== NON-SCHOOL DAY =====")
        print("1. Wake up")
        print("2. Eat breakfast")
        print("3. Clean my room")
        print("4. Work on personal projects")

    # These activities happen every day
    print("\n===== AFTER SCHOOL & EVENING =====")
    print("1. Finish homework or other tasks")
    print("2. Work on my coding projects")
    print("3. Have dinner")
    print("4. Prepare for tomorrow")
    print("5. Go to sleep")

    # Variable to record the ending time
    end_time = time.time()

    # Calculate how long the program took to execute
    duration = end_time - start_time

    print("\n===== PROGRAM SUMMARY =====")
    print("Your routine has been displayed!")
    print("Program execution time:", round(duration, 2), "seconds")


# Call the function to start the program
run_my_day()
