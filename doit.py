# check for even or odd integer

# function for even
def isEven(number): 
    return number % 2 == 0

# function for odd
def isOdd(number): 
    return not isEven(number)

# main program
if isEven(10):
     print('Even!')
else:
     print('Odd!')

