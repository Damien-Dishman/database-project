import sys
import os

db_file = "data.db"

class Keep:
    def __init__(self):
        self.data = []

    def set_value(self, key, value):
        for pair in self.data:
            if pair[0] == key:
                pair[1] = value
                return
        self.data.append([key, value])

    def get_value(self, key):
        for pair in self.data:
            if pair[0] == key:
                return pair[1] 
        return None
    
def write_to_file(data):
    with open(db_file, "a") as f:
        f.write(data + "\n")
        f.flush()

def load_file(keep): #define function to load the file on startup
    if not os.path.exists(db_file):
        return
    with open(db_file, "r") as f:
        for line in f:
            line = line.strip()
            if line.startswith("SET "):
                parts = line.split(" ", 2)
                if len(parts) == 3:
                    key = parts[1]
                    value = parts[2]
                    keep.set_value(key, value)

def main():
    keep = Keep()
    load_file(keep) #loads the file on startup, meeting 2.3 requirement to replay log

    for line in sys.stdin: #read commands from stdin for black box testing, allowing for multiple commands to be entered at once.
        line = line.strip()
        
        if line == "":
            continue
        if line == "EXIT":
            break

        parts = line.split(" ", 2) #breaks input into 3 parts, storing key, value, and command.

        if parts[0] == "SET" and len(parts) == 3: #sets key and value in list, making sure to not use dictionary/map as instructed
            key = parts[1]
            value = parts[2]
            write_to_file(f"SET {key} {value}") #keeps track of set commands in file to store across restarts. 
            keep.set_value(key, value)
            print(f"Set {key} to {value}")

        elif parts[0] == "GET" and len(parts) == 2:
            key = parts[1]
            value = keep.get_value(key)
            if value is not None:
                print(f"{key} = {value}")
            else:
                print("NOT FOUND")
        else:
            print("INVALID COMMAND")



if __name__ == "__main__":    
    main()