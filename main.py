
########################################################
# Task A10_T3
########################################################

import sys
from A10_TLib import bubbleSort, readValues, displayValues

def main() -> None:

    print("Program starting.")

    if len(sys.argv) == 2:
        Filename = sys.argv[1]
        print("The filename '{}' was passed via CLI.".format(Filename))
    else:
        Filename = input("Insert filename: ")

    Values = readValues(Filename)

    displayValues(Filename, Values, "Raw")

    bubbleSort(Values)
    displayValues(Filename, Values, "Ascending")

    bubbleSort(Values, False)
    displayValues(Filename, Values, "Descending")

    return None


if __name__ == "__main__":
    main()
