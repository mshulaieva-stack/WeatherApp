import os, dotenv

def read_env():
    path = os.path.abspath(os.path.join(__file__, "..", "..", "..", ".env"))
    if os.path.isfile(path = path):
        # print("env path", path)
        dotenv.load_dotenv(path)
read_env()
        
def get_env_key(key_env):
    return os.getenv(key_env)