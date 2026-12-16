

def f_to_c(f):
   
    if (isinstance(f, int) or isinstance(f, float)):
        return (f-32)*(5/9)
    else:
        raise TypeError("Only int or float is allowed.")

def c_to_f(c):
    if isinstance(c, (int, float)):
        return (9 / 5) * c + 32
    raise TypeError("Only int or float is allowed.")