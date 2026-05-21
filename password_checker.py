import re

def check_password_strength(password):
    if len(password) < 8:
        return "Weak PASSWORD must be atleast 8 chars"
    
    if not any(char.isdigit() for char in password):
        return "Weak PASSWORD must contain a digit"
    
    if not any(char.isupper() for char in password):
        return "Weak PASSWORD must contain Uppercase letter"

    if not any(char.islower() for char in password):
        return "Weak PASSWORD must contain Lowercase letter"
    
    if not re.search(r'[!@#$%^&*]', password):
        return "Medium PASSWORD must contain a special character"
    
    return "Strong Your PASSWORD is secured"

def password_checker():
    print("Welcome to the password strength checker")

    while True:
        password = input("Enter your password (or type 'exit' to quit): ")

        if password.lower() == 'exit':
            print("Thank you for using this tool MADE By Sparsha Nepal")
            break

        result = check_password_strength(password)
        print(result)

if __name__ == "__main__":
    password_checker()