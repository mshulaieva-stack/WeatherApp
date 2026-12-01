import json

def read_json(path_file):
    
    with open(path_file, mode= "r", encoding= "utf-8") as file:
        return json.load(file)