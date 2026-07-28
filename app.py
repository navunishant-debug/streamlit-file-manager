# streamlit-file-manager
📁 A sleek Streamlit-based web application to seamlessly create, read, overwrite, and delete files directly through an intuitive UI.


from pathlib import Path
def createfile():
    try:
        name = input("ENTER THE FILE NAME -> ")
        path = Path(name)
        if not path.exists():
            with open(path, "w") as f:
                content = input("ENTER THE CONTENT TO WRITE -> ")
                f.write(content)
                print(f"FILE {name} CREATED SUCCESSFULLY")
        else:
            print(f"FILE {name} ALREADY EXISTS")

    except Exception as e:
        print(f"ERROR OCCURRED: {e}")
def readfile():
        try:
            name = input("ENTER THE FILE NAME TO READ -> ")
            path = Path(name)
            if path.exists():
                with open(path, "r") as fs:
                    content = fs.read()
                    print("FILE CONTENTS:")
                    print(content)
            else:
                print(f"FILE {name} DOES NOT EXIST")
        except Exception as e:
            print(f"ERROR OCCURRED: {e}")
def updatefile():
        try:
            name = input("ENTER THE FILE NAME TO UPDATE -> ")
            path = Path(name)
            if path.exists():
                print("UPDATE OPTIONS:")
                print("1. renaming the file")
                print("2. Append to the file")
                print("3. Overwrite the file")

                choice = input("ENTER YOUR CHOICE (1/2/3) -> ")
                if choice == "1":
                    new_name = input("ENTER THE NEW FILE NAME -> ")
                    new_path = Path(new_name)
                    if not new_path.exists():
                        path.rename(new_path)
                        print(f"FILE {name} RENAMED TO {new_name} SUCCESSFULLY")
                    else:
                        print(f"FILE {new_name} ALREADY EXISTS")                    
                elif choice == "2":
                    with open(path, "a") as fs:
                        content = input("ENTER THE CONTENT TO APPEND -> ")
                        fs.write(content)
                        print(f"FILE {name} UPDATED SUCCESSFULLY")
                elif choice == "3":
                    with open(path, "w") as f:
                        content = input("ENTER THE CONTENT TO OVERWRITE -> ")
                        f.write(content)
                        print(f"FILE {name} OVERWRITTEN SUCCESSFULLY")
                else:
                    print("INVALID CHOICE")
        except Exception as e:
            print(f"ERROR OCCURRED: {e}")  
def deletefile():
        try:
            name = input("ENTER THE FILE NAME TO DELETE -> ")
            path = Path(name)
            if path.exists():
                path.unlink()
                print(f"FILE {name} DELETED SUCCESSFULLY")
            else:
                print(f"FILE {name} DOES NOT EXIST")
        except Exception as e:
            print(f"ERROR OCCURRED: {e}")
print("press 1 to create file")
print("press 2 to read file")
print("press 3 to update file")
print("press 4 to delete file")
a = int(input("ENTER YOUR CHOICE -> "))
if a == 1:
    createfile()
if a == 2:
    readfile()
if a == 3:
    updatefile()
if a == 4:
    deletefile()
