# Day 2 - Python Basics and Essentials
# AI Engineering Bootcamp

print("Hello AI Engineering Bootcamp")

# --- Variables ---
name = "Srinath"
day = 2
score = 78.5
is_learning = True

print("Name:", name)
print("Day:", day)
print("Score:", score)
print("Learning:", is_learning)


# --- Function ---
def get_grade(marks):
    """Return a grade based on marks."""
    # --- if/else statement ---
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    else:
        return "C"


# --- Loop ---
print("\nGrades for different scores:")
for marks in [95, 78.5, 60]:
    print(f"Score {marks} -> Grade {get_grade(marks)}")

print("\nCounting through the bootcamp days:")
for i in range(1, day + 1):
    print("Completed Day", i)
