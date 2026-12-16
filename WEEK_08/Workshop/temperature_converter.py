

def f_to_c(f):
<<<<<<< HEAD
   
=======
    '''Convert argument temperature from fahrenheit to celsius.'''
>>>>>>> 6763e3ff5c32132040c4b41ff62db5d21da78e16
    if (isinstance(f, int) or isinstance(f, float)):
        return (f-32)*(5/9)
    else:
        raise TypeError("Only int or float is allowed.")

def c_to_f(c):
<<<<<<< HEAD
    if isinstance(c, (int, float)):
        return (9 / 5) * c + 32
    raise TypeError("Only int or float is allowed.")
=======
    '''Convert argument temperature from celsius to fahrenheit.'''
    if isinstance(c, int) or isinstance(c, float):
        return (c * (9 / 5)) + 32
    else:
        raise TypeError("Only int or float is allowed.")
>>>>>>> 6763e3ff5c32132040c4b41ff62db5d21da78e16
