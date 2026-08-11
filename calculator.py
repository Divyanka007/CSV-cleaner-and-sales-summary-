#function for addition of two numbers.
def add(a,b):
  return(a+b)

#function to subtract two number.
def sub(a,b):
  return(a-b)

#function to multiply two numbers.
def multi(a,b):
  return(a*b)

#function to divide two numbers.
def div(a,b):
  if b==0:
    raise ZeroDivionError('Cannot divide zero!')
  return(a/b)

def main():
    print("SIMPLE CALCULATOR")
    print("Select Operation: 1. ADD , 2. SUBTRACT , 3. MULTIPLY , 4. DIVIDE")

    try:
        choice=input("Enter operation choice : 1/2/3/4: ")
        n1=float(input("Enter first number:"))
        n2=float(input("Enter second number:"))
        
        if choice=='1':
            print("Result:",add(n1,n2))
        elif choice=='2':
            print("Result:",sub(n1,n2))
        elif choice=='3':
            print("Result:",multi(n1,n2))
        elif choice=='4':
            print("Result:",div(n1,n2))
        else:
            print("Invalid input choice!")

    except ValueError:
        print("ERROR:enter valid numaric value ")

    except ZeroDivisionError as e:
        print("ERROR:",e)


if __name__ == "__main__": #__name__ is a built-in python varible which assigns the __main__ value to __name__ 
  main()
  
  
