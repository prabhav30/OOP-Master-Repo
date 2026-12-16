def is_even(n):
    '''Return True if n is an even integer, otherwise False.'''
    if isinstance(n, int):
        return n % 2 == 0
    else:
        raise TypeError("Only int is allowed.")

<<<<<<< HEAD
def average(numbers):
    
    if not isinstance(numbers, list):
        raise TypeError("Argument must be a list.")
    if len(numbers) == 0:
        raise ValueError("List must not be empty.")
    for number in numbers:
        if not isinstance(number, (int, float)):
            raise TypeError("All items must be int or float.")
    return sum(numbers) / len(numbers)
=======
 
>>>>>>> 6763e3ff5c32132040c4b41ff62db5d21da78e16
