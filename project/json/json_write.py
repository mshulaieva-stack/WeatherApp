import os, json

def write_json(name_file, data):
    
    path = os.path.abspath(os.path.join(__file__,"..", "..", "..", "data", name_file))
    with open(path, mode= "w", encoding= "utf-8") as file:
        json.dump(data, file, ensure_ascii= False, indent= 4)