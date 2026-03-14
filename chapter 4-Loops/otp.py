import random
OTP = random.randint(10000,99999)
print("otp is",OTP)
OTP = 0
while OTP != 0:
    D = OTP % 10
    REV = OTP * 10 + D
    REV // 10
    print("The revrese num is :",REV)





