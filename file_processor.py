def process_file():
    try:
        filename = input("Enter filename to read: ")
        
        # Read file
        with open(filename, 'r') as file:
            content = file.read()
        
        # Modify content (convert to uppercase and add line numbers)
        lines = content.split('\n')
        modified_lines = [f"{i+1}: {line.upper()}" for i, line in enumerate(lines)]
        modified_content = '\n'.join(modified_lines)
        
        # Write to new file
        new_filename = f"modified_{filename}"
        with open(new_filename, 'w') as file:
            file.write(modified_content)
        
        print(f"File processed successfully! Modified version saved as '{new_filename}'")
        
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    except PermissionError:
        print(f"Error: Permission denied to read '{filename}'.")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    process_file()