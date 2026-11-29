num1=float(input("Enter a Number1: "))
op=input("Entekhab Kon: + - * /: ")
num2=float(input("Enter a Number2: "))
if op =="+":
    print(num1+num2)
elif op =="-":
    print(num1-num2)
elif op =="*":
    print(num1*num2)
elif op =="/":
    if num2 !=0:
        print(num1/num2)
    else:
        print("Error! Taghsim Bar Sefr Momken Nist.")
else:
    print("Error! Entekhab Na Motabar Asst. ")
