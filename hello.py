print("Simple Calculator") 
num1 = float(input( "Pehla number:"))
op = input("Operator (+, -, *, /):" \
"")
num2 = float(input("Doosra number:"))

if op == "+":
    print("Answer =", num1 + num2)
elif op == "-":
     print("Answer =", num1 -  num2)
elif op == "*":
     print("Answer =", num1 * num2)
elif op == "**":
     print("Answer =", num1 ** num2)
elif op == "%":
     print("Answer =", num1 % num2)
elif op == "/":
     if num2 != 0: 
          print("Answer =", num1 /
                 num2)
     else:
          print("0 se divide nahi kar sakte.")
else:
     print("Galat operator.")
     
