import random as r

def genInt(start=1,stop=6):
    str_int = str(r.randint(start,stop))
    return str_int
    
def genFloat(start=0,stop=100):
    sig_fig = "." + str(r.randint(start,stop))
    str_float = f"{genInt()}{sig_fig:.2}"
    return str_float
