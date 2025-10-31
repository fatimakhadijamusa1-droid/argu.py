def greet(name,message='Hi'):
    return f"{message} {name}"
greeting=greet('john')
print(greeting)

def subtract(x,y):
    print (x)
    return x-y
print(subtract(5,10))

def my_function():
    '''demonstrates triple double quotes docstring and does nothing really,fatima'''
    '''fatima'''
    return None
print("using_doc_:")
print(my_function.__doc__)

def total_calc(bill_amount,tip_perc):
    total=bill_amount*(1+0.01*tip_perc)
    total=round(total,2)
    print(f"please pay${total}")
total_calc(150,20)

def cube(number):
    if number %3==0:
        