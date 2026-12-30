from app.ai_provider import get_response



def handle_command(command, session):

    session.update_activity()

    if(command.lower() == "help"):
        print("Available commands:")
        print("1. hint - Give hints to resolve error.")
        print("2. fix - show correction.")
        print("3. quit - Exit the tutor")

    elif(command.lower() == "hint"):
        if(session.analysis == None):
            print("Please provide Code and Error.")

        else:
            session.hint_level += 1

            if(session.hint_level == 1):
                print(session.analysis["hint_1"])

            elif(session.hint_level == 2):
                print(session.analysis["hint_2"])

            elif(session.hint_level == 3):
                print(session.analysis["hint_3"])

            else:
                print("All hints are shown. type 'fix' to see correction.")


    elif(command.lower() == "fix"):
        if(session.analysis == None):
            print("Please provide Code and Error.")

        else:
            print(session.analysis["fix_explanation"])
            print(session.analysis["fixed_code"])


    elif(command.lower() == "quit"):
        return True

    else:
        if command.lower().startswith("hint"):
            print("Invalid command. Type 'hint' to get the next hint.")

        else:
            response = get_response(command)
            print(response)

    return False