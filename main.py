# working with numbers
from pyscript import display, document


def greetings(e): # initializing a function
    username = document.getElementById('user_input').value # getting the data from a textbox


    display(f'Hello, {username}!  Welcome back.', target='result', append=False)

def adding_numbers(e): #Adds the two values. 
    first_number = float(document.getElementById('num1').value)
    second_number = float(document.getElementById('num2').value)
    sum = first_number + second_number

    display(f'The sum of {first_number} and {second_number} is {sum}', target='result', append=False)

def subtracting_numbers(e): #Subtracts the two values.
    first_number = float(document.getElementById('num1').value)
    second_number = float(document.getElementById('num2').value)
    difference = first_number - second_number

    display(f'The difference of {first_number} and {second_number} is {difference}', target='result', append=False)

def multiplying_numbers(e): #Multiplies the two values. 
    first_number = float(document.getElementById('num1').value)
    second_number = float(document.getElementById('num2').value)
    product = first_number * second_number

    display(f'The product of {first_number} and {second_number} is {product}', target='result', append=False)

def dividing_numbers(e): #Divides the two values. 
    first_number = float(document.getElementById('num1').value)
    second_number = float(document.getElementById('num2').value)
    quotient = first_number / second_number

    display(f'The quotient of {first_number} and {second_number} is {quotient}', target='result', append=False)