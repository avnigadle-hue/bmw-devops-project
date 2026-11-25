import subprocess
import sys

def run_command(command):

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=10
        )

        if result.returncode == 0:
            print("SUCCESS:", result.stdout.strip())

        else:
            print("FAILED:", result.stderr.strip())

    except FileNotFoundError:
        print("Command not installed or not in PATH")

    except subprocess.TimeoutExpired:
        print("Command timed out")


print("Checking Python")
run_command([sys.executable, "--version"])

print("\nChecking Git")
run_command(["git", "--version"])

print("\nChecking Docker")
run_command(["docker", "--version"])

print("\nChecking Application")
run_command([
    "curl.exe",
    "--fail",
    "--silent",
    "--show-error",
    "http://127.0.0.1:5000/health"
])