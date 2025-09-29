# Homework #1
# Hannah Guay | Submission Date: 09/20/2025
# KAGGLE FORMULA #

# IMPORT
import math

#####################################
# PART 1 #
#####################################

def calculate_formula(nteammates, rank, nteams, t):
    # Formula from Kaggle
    result = (
            100000 / math.sqrt(nteammates)
            * math.pow(rank,-0.75)
            * math.log10(1+math.log10(nteams))
            * math.exp(-t/500)
    )
    return result # Return result of formula when # are input for parameters (nteammates, rank, nteams, t)

def get_positive_input(prompt):
    # Get only a positive and nonzero output
    while True: # Start loop
        try:
            value = float(input(prompt)) # Shows message and waits for user input
            if value <= 0: # Checks input
                print("Value must be positive and nonzero.")
            else: # If the value entered is valid, then continue to next variable
                return value
        except ValueError: # If an input is not a number, return this error
            print("Invalid input, please enter a number.")

def main():
    # Use get_positive_input function for each parameter to make sure that inputs are positive and nonzero numbers
    nteammates = get_positive_input("Enter number of teammates: ")
    rank = get_positive_input("Enter team competition rank: ")
    nteams = get_positive_input("Enter number of teams in competition: ")

    while nteams < rank: # Start loop
        # Since you cannot have a higher rank # than the number of teams there are (e.g. rank = 13, nteams = 7), nteams must be >= rank
        print("Number of teams must be greater than or equal to rank.")
        nteams = get_positive_input("Enter number of teams: ")

    t = get_positive_input("Enter t: ")
    try:
        # Calculate formula and print result
        final_result = calculate_formula(nteammates, rank, nteams, t) # Calls calculate_formula function
        print("Final Result: ", final_result)
    except ValueError as e: # Prints error if applicable
        print("Error: ", e)

if __name__ == "__main__":
    main()

   ## NOTES
    # make sure all values are positive and nonzero
    # make sure number of teams is greater than or equal to rank

#####################################
# PART 2 #
#####################################

def main():
    # Use get_positive_input function for each parameter to make sure that inputs are positive and nonzero numbers
    nteammates = get_positive_input("Enter number of teammates: ")
    rank = get_positive_input("Enter rank: ")
    nteams = get_positive_input("Enter number of teams: ")

    while nteams < rank:
        # Since you cannot have a higher rank # than the number of teams there are, nteams must be >= rank
        print("Number of teams must be greater than or equal to rank.")
        nteams = get_positive_input("Enter number of teams: ")

    # 30 day increments
    print("\nPoints awarded over time:")
    print("Days\tPoints")
    for t in range(0, 361, 30): # t is applied to the formula in increments of 30 days for 360 days
        points = calculate_formula(nteammates, rank, nteams, t) # Calls calculate_formula function
        print(t, points)

if __name__ == "__main__":
    main()

    ## NOTES
    # no input number for t
    # print competition points in increments of 30 days for 360 days

#####################################
# PART 3 #
#####################################

def main():
    # Use get_positive_input function for each parameter to make sure that inputs are positive and nonzero numbers
    nteammates = get_positive_input("Enter number of teammates: ")
    rank = get_positive_input("Enter rank: ")
    nteams = get_positive_input("Enter number of teams: ")

    while nteams < rank:
        # Since you cannot have a higher rank # than the number of teams there are, nteams must be >= rank
        print("Number of teams must be greater than or equal to rank.")
        nteams = get_positive_input("Enter number of teams: ")

    # Daily increments
    print("\nPoints awarded over time:")
    print("Days\tPoints")
    for t in range(1, 361, 1): # t is applied to the formula in increments of 1 day for 360 days
        points = calculate_formula(nteammates, rank, nteams, t) # Calls calculate_formula function
        print(t, points)

if __name__ == "__main__":
    main();

    ## NOTES
    # no input number for t
    # print competition points in increments of 1 day for 360 days