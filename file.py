def main():
    # Ask the user for the file name
    filename = input("Enter the filename to read: ")

    try:
        # Open and read the file
        with open(filename, "r") as f:
            content = f.read()

        # Modify the content (example: make it uppercase)
        modified = content.upper()

        # Write to a new file
        new_file = "modified_" + filename
        with open(new_file, "w") as f:
            f.write(modified)

        print(f"Done ✅ New file saved as '{new_file}'")

    except FileNotFoundError:
        print("Error ❌: File not found.")
    except Exception as e:
        print("Error ❌:", e)

if __name__ == "__main__":
    main()
