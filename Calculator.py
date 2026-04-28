num1=float(input("Enter a Number1: "))
num2=float(input("Enter a Number2: "))
print("Enter a Math: ")
print("1.+")
print("2.-")
print("3.*")
print("4./")
choice=input("1-2-3-4 Enter a Number Math: ")
if choice == "1":
    result= num1+num2
    print("natijeh jame: ",int(result))
elif choice == "2":
    result = num1-num2
    print("natijeh tafrigh: ",int(result))
elif choice == "3":
    result= num1*num2
    print("natijeh zarb: ",int(result)) 
elif choice == "4":
    if num2 !=0:
        result=num1/num2
        print("natijeh taghsim: ",int(result))
    else:
        print("Error! taghsim bar sefr emkan pazir nist.")
else:
    print("Error! entekhab shoma na motabar asst.")
