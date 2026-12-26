import os
import json
from dotenv import load_dotenv

is_env_loaded = load_dotenv()

if not is_env_loaded:
    print("Fail to load the env")
    exit(1)


