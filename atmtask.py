#ATM machine
a=100000
while True:
    c=input("Insert the card:")
    if c=="c" :
        print("Welcome Mastan Bee")
        p=input("Enter the passowrd:")
        if p=="1234" :
            print("options-->1. check the balance\t\t 2.Withdraw ")
            o=int(input("Enter option:"))
            if o==1 :
                print("The balance is:",a)
            elif o==2 :
                am=int(input("Enter the amount for withdraw:"))
                if am>a :
                    print("Insufficient balance")
                else :
                    print("The remaining balace is:",a-am)
            else :
                print("Invalid option, please recheck the options")
        else :
            print("Invalid password, please recheck the password")
    else :
        print("Invalid card, Please insert again")
    q=input("Want to continue:")
    if q=="q":
        break
