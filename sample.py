 # creating calculator 
print("start  the calucation") 
a=int (input("enter the first number: "))
b=int (input("enter the sencon number :"))
c=input ("enter operator: ")
if c == "+":
    print("the suum of : ",a+b)
elif c == "-":
    print("rhe subtraction of : ",a-b)
elif c == "*":
    print("the multiplication of : ",a*b)
elif c == "/":
    print("the division of :",a/b)
else:
    print("Invalid number ")
