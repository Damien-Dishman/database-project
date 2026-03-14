import sys
import os

db_file = "data.db"

class KeepAs: #create and initalize the class "KeepAs"
    def __init__(self):
        self.data = []

    def set_value(self, key, value): #Sets the value of key in data list, updating if already exists. 
        for pair in self.data:
            if pair[0] == key:
                pair[1] = value
                return
        self.data.append([key, value]) #If doesn't exist, add pair to data.

    def get_value(self, key): #Returns value of key in data.
        for pair in self.data:
            if pair[0] == key:
                return pair[1] 
        return None

def main(): #Main function
    keep = KeepAs() #create instance of KeepAs class

    for line in sys.stdin: #Read input intil end of file or EXIT
        line = line.strip()
        
        if line == "":
            continue
        if line == "EXIT":
            break

        parts = line.split(" ", 2) #split line into parts, command, key, value

        if parts[0] == "SET" and len(parts) == 3: #If command = SET, set key to value
            key = parts[1]
            value = parts[2]
            keep.set_value(key, value)
            print(f"Set {key} to {value}")

        elif parts[0] == "GET" and len(parts) == 2: #If command = GET, return value of key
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