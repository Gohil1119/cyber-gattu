from core.utils import check_file_exists

def get_user_input():
    while True:
        handshake = input("Enter handshake file path: ")
        if check_file_exists(handshake):
            break

    hint = input("Enter password hint (name): ")

    print("\nChoose Mode:")
    print("1. Numbers only")
    print("2. Name-based")
    print("3. Hybrid")

    mode = input("Enter choice: ")

    return handshake, hint, mode