# cyber_bot.py

def welcome():
    print("👾 Welcome to Cybersecurity Helper Bot!")
    print("How can I help you today?")
    print("1. What is phishing?")
    print("2. How to stay safe online?")
    print("3. What is 2FA?")
    print("4. Exit")

def bot():
    while True:
        welcome()
        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            print("\nPhishing is a cyber attack that tricks people into revealing sensitive information by pretending to be a trusted source.\n")
        elif choice == '2':
            print("\nTo stay safe online, use strong passwords, enable two-factor authentication, and avoid clicking unknown links.\n")
        elif choice == '3':
            print("\n2FA (Two-Factor Authentication) adds an extra layer of security by requiring a second form of verification.\n")
        elif choice == '4':
            print("Thank you for using Cybersecurity Helper Bot. Stay safe! 🔐")
            break
        else:
            print("Invalid input. Please choose a valid option.\n")

if __name__ == "__main__":
    bot()
