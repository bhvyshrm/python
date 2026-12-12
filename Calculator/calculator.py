#Calculator Python 

# Addition
def add(a, b):
    return a + b

# Subtraction
def sub(a, b):
    return a - b

# Multiply
def multiply(a, b):
    return a * b

# Divide
def divide(a, b):
    return a / b

# Average
def avg(a, b):
    return (a + b)/2 

# User Input 
print("Please Select a Operation: \n " \
      "1.Addition\n"\
        "2.Subtraction\n"\
            "3.Multiplication\n"\
                "4.Division\n"\
                    "5.Average\n")

select = int(input("Select a Operation form 1,2,3,4,5: "))

number1 = int(input("enter first number: "))
number2 = int(input("enter second number: "))


# Print the result

if select == 1:
    print("Sum of two number is : ",\
          add(number1 , number2))\
          
elif select == 2:
    print("Sub of two number is : ",\
          sub(number1 , number2))
    
elif select == 3:
    print("Multiplication of two number is : ",\
          multiply(number1 , number2))
    
elif select == 4:
    print("Division of two number is : ",\
          divide(number1 , number2))
    
elif select == 5:
    print("Average of two number is : ",\
          avg(number1 , number2))

else:
    print("Invalid!")

    