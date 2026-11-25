def analyze_logs():

    warnings = 0
    errors = 0
    normal = 0

    try:
        with open("system.log", "r") as file:

            for line in file:

                if " - WARNING - " in line:
                    warnings += 1
                    print(line.strip())

                elif " - ERROR - " in line:
                    errors += 1
                    print(line.strip())

                elif " - INFO - " in line:
                    normal += 1

        print("\nLog Summary")
        print("Normal events:", normal)
        print("Warnings:", warnings)
        print("Errors:", errors)

    except FileNotFoundError:
        print("Log file not found")

if __name__ == "__main__":
    analyze_logs()