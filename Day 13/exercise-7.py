def calculate ():
    try:    
        num1 = int (input ("Enter 1st Number - > "))
        num2 = int (input ("Enter 2nd Number - > "))

        operator = input("Enter Operatior (+ ,- ,*, /) :- ")
        if operator == '+':
            res = num1 + num2

        elif operator == '-':
            res = num1 - num2

        elif operator == '*':
            res = num1 * num2

        elif operator == '/':
            res = num1 / num2

        else:
            raise ValueError ("Invalid Values")

    except ValueError as e:
        print ("Input Error", e)

    except ZeroDivisionError as e:
        print ("Numbers cannot be divided by zero", e)


    else:
        print ("result - > ", res)

    finally:
        print ("Thank You")


calculate()
