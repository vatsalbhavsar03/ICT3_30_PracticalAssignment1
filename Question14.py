def is_prime(n):
    """Check if a number is a prime number."""
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True

def display_primes(start, end):
    """Display all prime numbers in a given range."""
    print(f"Prime numbers between {start} and {end} are:")
    for num in range(start, end + 1):
        if is_prime(num):
            print(num, end=" ")
    print()  

# Example usage:
try:
    start_range = int(input("Enter the start of the range: "))
    end_range = int(input("Enter the end of the range: "))
    
    if start_range > end_range:
        print("Invalid range. Start must be less than or equal to end.")
    else:
        display_primes(start_range, end_range)

except ValueError:
    print("Please enter valid integers.")
