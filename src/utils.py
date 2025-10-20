import os
from pathlib import Path

def load_env():
    env_path = Path(__file__).resolve().parents[1] / '.env'
    if env_path.exists():
        with open(env_path) as f:
            for line in f:
                if line.strip() and not line.startswith('#'):
                    key, value = line.strip().split('=', 1)
                    os.environ[key] = value
    else:
        print(".env file not found at", env_path)

