#Email Autamation - wzkk hufx fepb bgae
import random
import math
import smtplib

digits="0123456789"
OTP=''

for i in range(6):
    OTP+=digits[math.floor(random.random()*10)]
msg=OTP+" "+"is your OTP."

s=smtplib.SMTP('smtp.gmail.com',587)#587 protocal for email generation.
s.starttls()#encryption for security
s.login("saivenkat.kodali@gmail.com","wzkk hufx fepb bgae")
user="saivenkat.kodali@gmail.com"
mailid=input('Enter the mail: ')
s.sendmail(user,mailid,msg)
while True:
    otp=input("Enter the OTP: ")
    if otp==OTP:
        print("OTP is correct.")
    else:
        print("OTP is incorrect.")
            
