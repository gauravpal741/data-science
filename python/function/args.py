"""
*args :  Variable Length Positional Argument 
kwargs : Variable Length keyword Argument 
"""
def add(*args):
    # args (10,20,30,40,50) tuple 
    #print(args)
    for item in args:
        print(item)
add(10,20,30,40,50)