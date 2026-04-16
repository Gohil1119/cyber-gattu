import os
import subprocess

from modules.banner import show_banner
from modules.input_handler import get_user_input
from core.generator import generate_passwords
from core.cracker import test_password


def run_setup():
    # Check if aircrack-ng is installed
    if os.system("which aircrack-ng > /dev/null 2>&1") != 0:
        print("[!] Aircrack-ng not found. Running setup...")

        try:
            subprocess.run(["chmod", "+x", "setup.sh"])
            subprocess.run(["./setup.sh"])
        except Exception as e:
            print(f"Setup failed: {e}")
    else:
        print("[+] Dependencies already installed.")


def main():
    run_setup()  # 🔥 Auto setup

    show_banner()

    handshake, hint, mode = get_user_input()

    print("\n[+] Starting attack...\n")

    found = False

    for password in generate_passwords(hint, mode):
        print(f"Trying: {password}")

        if test_password(handshake, password):
            print(f"\n[+] PASSWORD FOUND: {password}")

            with open("output/results.txt", "a") as f:
                f.write(f"{password}\n")

            found = True
            break

    if not found:
        print("\n[-] Password not found.")


if __name__ == "__main__":
    main()