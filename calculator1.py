#making a calculator
print("Calculator")
print("1=Addition\n2=Substraction\n3=Multiplication\n4=Division")
num=int(input("Enter num1="))
num1=int(input("Enter num2="))
choice=int(input("Enter choice="))
if choice==1:
        print("Sum of number=",num+num1)
elif choice==2:
        print("sub of number=",num-num1)
elif choice==3:
        print("multiplication of number=",num*num1)
elif choice==4:
        print("Division of number=",num/num1)
    