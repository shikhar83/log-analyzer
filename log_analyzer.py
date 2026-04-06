import sys

#file_path = input("Enter the file path: ")
error = 0
warning = 0
info = 0
try:
    file_name = sys.argv[1]
    print(f"Opening file: {file_name}")
    with open(file_name, "r") as file:
        logs  = file.readlines()
    for log in logs:
        log = log.strip()
        if "ERROR" in log:
            error += 1
        elif "WARNING" in log:
            warning += 1
        elif "INFO" in log:
            info += 1

    print("\nLog Summary:")
    print(f"Total ERROR   : {error}")
    print(f"Total WARNING : {warning}")
    print(f"Total INFO    : {info}")

except IndexError:
    print("Please povide a file name.")
except FileNotFoundError:
    print("File not found. Please check the path.")