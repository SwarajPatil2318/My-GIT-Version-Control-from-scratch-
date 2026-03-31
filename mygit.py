import sys
import os
import hashlib


command = sys.argv[1]
if command == "init":
    if os.path.exists(".mygit"):
        print("Repository Already Exists")
    else:
        os.mkdir(".mygit")
        os.mkdir(".mygit/objects")
        open(".mygit/index","w").close()
        open(".mygit/head","w").close()
        print("Init Command Triggered")

elif command == "add":
    if len(sys.argv) < 3:
        print("Command should be python3 mygit.py add <file>")
        exit()
    if not os.path.exists(sys.argv[2]):
        print("File Not Exist")
        exit()

    with open(sys.argv[2],"r") as f:
        data = f.read()

    hash = hashlib.sha1(data.encode()).hexdigest()

    # deduplication(we are making the content the hash if hash match so content isnt change so no new snapshot created)
    path = f".mygit/objects/{hash}"
    if not os.path.exists(path):
        with open(path,"w") as s:
            s.write(data)
    
    index_data = {}

    if os.path.exists(".mygit/index"):
        with open(".mygit/index","r") as f:
            lines = f.readlines()
        
        for line in lines:
            name, h  = line.strip().split()
            index_data[name] = h
        
    filename = sys.argv[2]
    index_data[filename] = hash

    with open(".mygit/index" ,"w") as f:
        for name, h in index_data.items():
            f.write(f"{name} {h}\n" )
print(index_data)