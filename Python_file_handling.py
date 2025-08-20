# File Handling and Exception Handling Assignment

def file_read_write():
    try:
        # Ask the user for the input file name
        input_file = input("Enter the name of the file to read: ")

        # Try opening the file for reading
        with open(input_file, "r") as f:
            content = f.read()

        # Modify the content (for example, make it uppercase)
        modified_content = content.upper()

        # Define the output file
        output_file = "modified_" + input_file

        # Write the modified content into a new file
        with open(output_file, "w") as f:
            f.write(modified_content)

        print(f"✅ File has been read and modified successfully. Saved as '{output_file}'")

    except FileNotFoundError:
        print("❌ Error: The file you entered does not exist.")
    except PermissionError:
        print("❌ Error: You don’t have permission to read this file.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


# Run the function
file_read_write()
