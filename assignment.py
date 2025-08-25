def main():
    filename = input("Enter the name of the file to read: ")

    try:
        with open(filename, 'r') as file:
            content = file.read()
    except FileNotFoundError:
        print("Error: File not found.")
        return
    except IOError:
        print("Error: Could not read the file.")
        return

    # Modify the content - for example, convert it to uppercase
    modified_content = content.upper()

    # Write to a new file
    new_filename = "modified_" + filename
    try:
        with open(new_filename, 'w') as new_file:
            new_file.write(modified_content)
        print(f"Modified content written to '{new_filename}'.")
    except IOError:
        print("Error: Could not write to the new file.")

if __name__ == "__main__":
    main()
