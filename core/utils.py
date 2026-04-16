import os

def check_file_exists(path):
    if not os.path.isfile(path):
        print("[-] File does not exist!")
        return False
    return True