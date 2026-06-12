Password = "Codingal123"

while True:
    # Prompt the user for input
    user_input = input("Enter the password: ")
    
    # Check if the input matches the correct password
    if user_input == Password:
        print("Access Granted!")
        break  # This exits the while loop immediately
    else:
        print("Incorrect password. Please try again.\n")