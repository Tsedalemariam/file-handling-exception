def modify_content(text):
    # Change text to uppercase as an example modification
    return text.upper()

def read_and_write_file():
    filename = input("Enter the filename to read: ")
    
    try:
        with open(filename, "r") as file:
            content = file.read()
        
        modified = modify_content(content)
        
        new_filename = "modified_" + filename
        with open(new_filename, "w") as new_file:
            new_file.write(modified)
        
        print(f"Modified content saved to '{new_filename}'")
    
    except FileNotFoundError:
        print("File not found. Please check the filename and try again.")
    except IOError:
        print("Cannot read the file. Check file permissions.")
    except Exception as e:
        print(f"Unexpected error: {e}")

read_and_write_file()