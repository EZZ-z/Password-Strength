import string

SYMBOLS = set(string.punctuation)
min_length = 8
strong_length = 12

def analyze (password:str)-> dict:

    length = len(password)

    has_upper = any(char.isupper() for char in password)
    has_lower = any(char.islower() for char in password)
    has_digit = any(char.isdigit() for char in password)
    has_symbol = any(char in SYMBOLS for char in password)

    score = sum([has_upper, has_lower, has_digit, has_symbol])

    if length < min_length:
        strength="Weak"

    elif length >= strong_length and score >=3:
        strength="Strong"
    elif length >= min_length and score >=2:
        strength="Medium"
    else:
        strength="Weak"

    return {
        "length" :length,
        "has_upper" :has_upper,
        "has_lower" :has_lower,
        "has_digit" :has_digit,
        "has_symbol" :has_symbol,
        "score": score,
        "strength" :strength,
    }

def printREPORT(password:str)->None:
    result = analyze(password)

    print (f"\nPassword: {'*' * len(password)}")
    #print (f"Length: {result['length']} characters")
    #print (f"UpperCase letter : {'Yes'if result['has_upper'] else 'No'}")
    #print (f"LowerCase letter: {'Yes'if result['has_lower'] else 'No'}")
    #print (f"Digit : {'Yes'if result['has_digit'] else 'No'}")
    #print (f"Symbol: {'Yes'if result['has_symbol'] else 'No'}")
    print(f"Strength: {result['strength']}")

    return result


def main():
    print ("=" *50)
    print ("PASSWORD SRTRENGTH")
    print ("="*50)

    while True:
        password = input("Enter The Password: ")

        if password.lower() == "exit":
            print ("Goodbye")
            break

        if password=="":
            print ("Password is empty, try again")
            continue

        result = printREPORT(password)

        if result["strength"]=="Strong":
            print ("Well Done! This password is strong.")
            break
        else:
            print ("This Password is not strong! please try another password.")

if __name__ == "__main__":
    main()