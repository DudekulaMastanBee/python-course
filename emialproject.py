# gmail app pass: fvdv awvo aria wlye
#email automation
#otp generation
'''import random
import math
import smtplib #simple mail transfer protocol library

digit="0123456789"
OTP=""
for i in range(6) :
    OTP+=digit[math.floor(random.random()*10)]
otp=OTP+"is your otp"
msg=otp

s=smtplib.SMTP("smtp.gmail.com",587)
s.starttls() # used to convert the text to encrypted text
s.login("mastanbeedudekula990@gmail.com","dhza ajwe vale ocdy")
user="mastanbeedudekula990@gmail.com"
email=input("enter the mail to whom you want to send the mail:")
s.sendmail(user,email,msg)

while True:
    a=input("enter the otp:")
    if a==OTP :
        print("Otp is correct")
        break
    else :
        print("Otp is wrong")'''
