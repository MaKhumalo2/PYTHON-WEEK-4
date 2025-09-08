import shutil
import os

def modify_content(content):
    """
    Function to modify the file content.
    For now, we'll convert everything to uppercase.
    You can customize this later if needed.
    """
    return content.upper()


def read_write_with_backup():
    try:
        # Step 1: Ask for the input file
        input_file = input("Enter the name of the file to read: ")

        # Step 2: Check if the file exists
        if not os.path.exists(input_file):
            print("\n❌ Error: The file you entered does not exist.")
            return

        # Step 3: Create a backup file
        backup_file = input_file + ".bak"
        shutil.copy(input_file, backup_file)
        print(f"🗄️ Backup created: {backup_file}")

        # Step 4: Read the file content
        with open(input_file, "r") as file:
            content = file.read()

        # Step 5: Modify the content
        modified_content = modify_content(content)

        # Step 6: Ask for the output filename
        output_file = input("Enter the name of the new file to save the modified content: ")

        # Step 7: Write the modified content to the new file
        with open(output_file, "w") as file:
            file.write(modified_content)

        print(f"\n✅ Success! Modified content has been saved to '{output_file}'.")
        print(f"📂 Original file backed up as '{backup_file}'.")

    except PermissionError:
        print("\n⚠️ Error: You don't have permission to read or write this file.")
    except shutil.SameFileError:
        print("\n⚠️ Error: Backup file name conflicts with the original file.")
    except Exception as e:
        print(f"\n🚨 An unexpected error occurred: {e}")


# Run the program
read_write_with_backup()
