import subprocess

def test_password(handshake_file, password):
    try:
        command = [
            "aircrack-ng",
            "-w", "-",   # read from stdin
            handshake_file
        ]

        process = subprocess.Popen(
            command,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )

        stdout, stderr = process.communicate(input=password)

        if "KEY FOUND!" in stdout:
            return True

    except Exception as e:
        print(f"Error: {e}")

    return False