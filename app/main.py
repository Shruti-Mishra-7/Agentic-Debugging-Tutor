from app.command_handler import handle_command
from app.user_data import save_user_name, load_user_name
from app.ai_provider import get_debugging_analysis
import uuid
from app.session_manager import create_session

def main():
    print("Welcome to Agentic Debugging Tutor!")

    user_name = load_user_name()

    if user_name is None:

        user_name = input("Enter your name: ")
        save_user_name(user_name)
        
    print("Hello,", user_name)


    code = input("Enter your code:\n")
    error_message = input("Enter error message:\n")

    current_analysis = get_debugging_analysis(code, error_message)
    session_id = str(uuid.uuid4())

    session = create_session(session_id, code, error_message, current_analysis)
    

    while True:
        user_input = input("Enter your command: ")

        should_quit = handle_command(user_input, session)

        if should_quit == True:
            print("Bye! Have a nice day.")
            break



if __name__ == "__main__":
    main()