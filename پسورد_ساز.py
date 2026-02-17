import random

lower = "abcdefghijklmnopqrstuvwxyz"
upper = "ABCDEFGHIJKLMNOPQRSTUWXYZ"
numbers = "0123456789"
symbols = ":;?.,!@#$%&*{})(=_|°></][+-÷×"
alls = lower + upper + numbers + symbols

while True:
    print("Choose a choice: \n1)Make a password \n2)Exit")
    choice = input("your choice: ")    
    if choice == "1":
        length = int(input("Enter the number of characters:"))
        password = "".join(random.sample(alls,length))
        print(password)
    elif choose == "2":  
         break