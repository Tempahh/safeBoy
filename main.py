# Read the input file, filter safe lines, print a total, and return safe values.
def read_safe_values(file_path):
    # Store every line that passes the safety check.
    safe_values = []
    # Open the file in read mode.
    with open(file_path, 'r') as file:
        # Process one line at a time.
        for line in file:
            # Remove leading/trailing whitespace and newline characters.
            value = line.strip()
            # Keep the line only if it is considered safe.
            if is_safe_value(value):
                safe_values.append(value)
    # Print the number of safe lines found.
    print(f"Total number of safe values found: {len(safe_values)}")
    # Return the filtered results.
    return safe_values
    
# Check whether a space-separated sequence is strictly ascending or descending
# with adjacent differences of exactly 1, 2, or 3.
def is_safe_value(value):
    # Split a line like "7 6 4 2 1" into tokens.
    parts = value.split()
    # Need at least two numbers to compare adjacent values.
    if len(parts) < 2:
        return False  # A single value cannot be considered a safe value

    # Convert every token to an integer.
    try:
        numbers = [int(part) for part in parts]
    # If any token is not a valid integer, mark line as unsafe.
    except ValueError:
        return False

    # Compute differences between each pair of adjacent numbers.
    diffs = [numbers[i] - numbers[i - 1] for i in range(1, len(numbers))]
    # Reject if any adjacent step is not 1, 2, or 3 in magnitude.
    if any(abs(diff) not in (1, 2, 3) for diff in diffs):
        return False

    # True only if every step is positive.
    ascending = all(diff > 0 for diff in diffs)
    # True only if every step is negative.
    descending = all(diff < 0 for diff in diffs)
    # Safe if sequence is fully ascending or fully descending.
    return ascending or descending

# Program entry point: read file, compute safe values, and print them.
def main():
    file_path = r'C:\Users\chinedu.orjiogo\Documents\safeBoy\safe_values.txt'
    safe_values = read_safe_values(file_path)
    print("Safe values:")
    for value in safe_values:
        print(value)
        

if __name__ == "__main__":
    main()
