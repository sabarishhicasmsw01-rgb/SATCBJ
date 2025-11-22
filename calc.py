print('simple calculator'.center(50))

num1=float(input("enter the number:"))
num2=float(input("enter the number"))

print("chose operation")
print("1.+")
print("2.-")
print("3.*")
print("4./")

choice=input("enter the number")
if choice=="1":
    print("result:",num1+num2)
elif choice=="2":
    print("result:",num1-num2)
elif choice=="3":
    print("result:",num1*num2)
elif choice=="4":
    if choice!= 0:
        print("invalid entry")
    else:
        print("result:",num1/num2)

else:
    print("cant caculate")

