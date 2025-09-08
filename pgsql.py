import shutil

input_file = input("Enter the name of the file to read: ")
backup_file = input_file + ".bak"
shutil.copy(input_file, backup_file)
print(f"🗄️ Backup created: {backup_file}")

output_file = input("Enter the name of the new file to save the modified content: ")

with open(input_file, "r") as f:
	content = f.read()

# Here you can modify the content as needed, for now we just copy it
modified_content = content

with open(output_file, "w") as f:
	f.write(modified_content)

print(f"\n✅ Success! Modified content has been saved to '{output_file}'.")
print(f"📂 Original file backed up as '{backup_file}'.")
