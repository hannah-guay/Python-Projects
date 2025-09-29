# Homework #1
# Hannah Guay | Submission Date: 09/20/2025
# STRING SPACES #

def main():
    # Have the user enter a string
    string = input('Please enter a string: ')
    # Split the string using .split()
    split = string.split()
    # Get the length of the split using len(), or number of splits within the string
    length = len(split)
    # Get sum of the characters within the string using sum(), excluding spaces
    count = sum(len(s) for s in split)

    # Print results
    print("Original String: ", string)
    print("Split String: ", split)
    print("Number of Splits: ", length)
    print("Number of Characters: ", count)

if __name__ == '__main__':
    main()