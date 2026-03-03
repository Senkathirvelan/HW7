def classify_character():
   
    iinput = input("Enter a single character--- ")
    if len(iinput) != 1:
        print("Error: Please enter exactly one character")
        return
    char = iinput[0]
    print(f"The character entered is: '{char}'")
    if char.isalpha():
        if char.isupper():
            print(f"'{char}' is an alphabetical character and it is uppercase")
        elif char.islower():
            print(f"'{char}' is an alphabetical character and it is lowercase")
    elif char.isdigit():
        print(f"'{char}' is a numerical character (digit)")
    else:
       
        print(f"'{char}' is a special character")
classify_character()