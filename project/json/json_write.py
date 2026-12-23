import os, json

def write_json(name_file, data, folder):
    
    path = os.path.abspath(os.path.join(__file__,"..", "..", "..", folder, name_file))
    with open(path, mode= "w", encoding= "utf-8") as file:
        json.dump(data, file, ensure_ascii= False, indent= 4)