"""
*args :  Variable Length Positional Argument 
**kwargs : Variable Length keyword Argument (key:value)
"""
def add(**kwargs):
    print(kwargs)
add(id=1, name='admin')