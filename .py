def shutdown(command):
    if command == "yes":
        print("Shutting down...")
    elif command == "no":
        print("Shutdown cancelled.")
    else:
        print("Invalid command.")

choice = input("Do you want to shutdown? (yes/no): ")
shutdown(choice)