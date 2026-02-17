while True:
    print("Select options:\n 1)Encryption\n 2)Decryption\n 3)Exit")
    choice = input('your choice: ')
    if choice == '1':
        plain_text =input('text: ')
        Encryption_text= ''
        for c in plain_text:
             x = ord(c)*2 +5
             Encryption_text += chr(x)
        print('Encryption_text',Encryption_text)
    elif choice == '2':
        plain_text =input('text: ')
        Encryption_text= ''
        for c in plain_text:
            x = (ord(c)-5)//2
            Encryption_text += chr(x)
        print('Encryption_text',Encryption_text)
    elif choice =='3':
         print('goodbye!')
         break
         
    else:
         print('your choice is wrong')
            
            
        
        
    
            