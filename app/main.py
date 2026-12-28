from app.command_handler import handle_command
def main():
    print("Welcome to Agentic Debuggnig Tutor!")

    user_name = input("Enter your name: ")
    print("Hello,", user_name)

    while True:
        user_input = input("Enter your command: ")

        should_quit = handle_command(user_input)

        if should_quit == True:
            print("Bye! Have a nice day.")
            break





if __name__ == "__main__":
    main()