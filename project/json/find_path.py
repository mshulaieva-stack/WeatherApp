import os

def search_path(file_name):
    return os.path.abspath(os.path.join(__file__, "..", "..", file_name))