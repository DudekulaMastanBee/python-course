un="massu"
ps="massu@123"

attempt=0
'''for i in range(3) :
    if user_name :
        if user_name==un :
            if pass_word:
                if pass_word==ps :
                    print("login completed")
                    break
                else :
                    print("password is wrong")
            else :
                print("enter password")
        else :
            print("Invalid username")
    else :
        print("enter username")
while attempt <3 :
    if user_name :
        if user_name==un :
            if pass_word:
                if pass_word==ps :
                    print("login completed")
                    break
                else :
                    print("password is wrong")
                    attempt=attempt+1
            else :
                print("enter password")
                attempt=attempt+1
        else :
            print("Invalid username")
            attempt=attempt+1
    else :
        print("enter username")
        attempt=attempt+1'''


'''while attempt <3 :
    user_name=input("user_name:")
    pass_word=input("password:")
    if user_name :
        if user_name==un :
            if pass_word:
                if pass_word==ps :
                    print("login completed")
                    break
                else :
                    print("password is wrong")
                retrun True
                    attempt=attempt+1
            else :
                print("enter password")
                attempt=attempt+1
        else :
            print("Invalid username")
            attempt=attempt+1
    else :
        print("enter username")
        attempt=attempt+1
        #user_name=input()'''
    Return False

id=int(input())
units=int(input())
b=(units*5)+50
print("id:",id,"bill:",b)

        
            
