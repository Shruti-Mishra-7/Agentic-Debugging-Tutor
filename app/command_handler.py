from app.ai_provider import get_response

def handle_command(command):
    if(command.lower() == "help"):
        print("Available commands:")
        print("1. help - Show available commands")
        print("2. quit - Exit the tutor")

    elif(command.lower() == "quit"):
        return True

    else:
        response = get_response(command)
        print(response)

    return False