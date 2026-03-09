# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
# pr_calculator.py
# Personal Record (1RM) Weightlifting Calculator

def epley_formula(weight, reps):
    return weight * (1 + reps / 35)

def brzycki_formula(weight, reps):
    if reps >= 37:  # Avoid division by zero or negative
        raise ValueError("Reps too high for Brzycki formula.")
    return (weight * 36) / (37 - reps)

def lombardi_formula(weight, reps):
    return weight * (reps ** 0.10)

def get_positive_float(prompt):
    """Safely get a positive float from user input."""
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("Please enter a positive number.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a number.")

def main():
    print("=== Personal Record (1RM) Calculator ===")
    weight = get_positive_float("Enter the weight lifted (lbs or kg): ")
    reps = get_positive_float("Enter the number of reps performed: ")

    if reps < 1:
        print("Reps must be at least 1.")
        return

    try:
        epley = epley_formula(weight, reps)
        brzycki = brzycki_formula(weight, reps)
        lombardi = lombardi_formula(weight, reps)

        print("\nEstimated One-Rep Max (1RM):")
        print(f"Epley Formula   : {epley:.2f}")
        print(f"Brzycki Formula : {brzycki:.2f}")
        print(f"Lombardi Formula: {lombardi:.2f}")

        avg_1rm = (epley + brzycki + lombardi) / 3
        print(f"\nAverage Estimated 1RM: {avg_1rm:.2f}")

    except ValueError as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
