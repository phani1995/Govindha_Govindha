from pathlib import Path

# Base directory of the project
BASE_DIR = Path(__file__).resolve().parent

# Data directories
DATA_DIR = BASE_DIR / 'data'
WEB_APP_DATA_DIR = BASE_DIR / 'labeling-web-app' / 'data'

# Data files
CHAT_LOGS_CSV = DATA_DIR / 'chat_logs.csv'
INPUT_CHAT_FILE = DATA_DIR / '_chat.txt'
LABELED_AMOUNTS_CSV = WEB_APP_DATA_DIR / 'labeled_amounts.csv'

# Other constants
USERS = ['Phani Madhusudhan', 'Mavullu ❤️']
