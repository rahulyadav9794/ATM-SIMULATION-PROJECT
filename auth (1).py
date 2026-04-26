def check_pin():
    print("welcome to sarva haryana gramin bank")
    print ("please insert your card")


    password=9794
    pin=int(input("enter the PIN"))
    
    if pin==password:
        print("LOGIN SUCCESFUL")
        return True
    else:
        print("\nWORNG PIN \n\nPLEASE TRY AGAIN")
        return False