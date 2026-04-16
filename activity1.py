# Get user input for the range
start = int(input("Enter the starting number: "))
end = int(input("Enter the ending number: "))

# Create a list of square values for numbers in the range
squares = [x**2 for x in range(start, end + 1)]

# Separate into odd and even values
even_squares = [s for s in squares if s % 2 == 0]
odd_squares = [s for s in squares if s % 2 != 0]

# Display the results
print(f"Total Squares: {squares}")
print(f"Even Squares: {even_squares}")
print(f"Odd Squares: {odd_squares}")
