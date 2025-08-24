from flask import Flask, render_template, request, redirect, url_for
import csv
from pathlib import Path

app = Flask(__name__)

# Define file paths using Path objects
WEB_APP_DIR = Path(__file__).resolve().parent
DATA_DIR = WEB_APP_DIR / 'data'
CHAT_LOGS_PATH = DATA_DIR / 'chat_logs.csv'
LABELED_AMOUNTS_PATH = DATA_DIR / 'labeled_amounts.csv'

# In-memory store for data and labeled timestamps
data = []
labeled_timestamps = set()

def load_data():
    """Loads chat log data from the CSV file."""
    global data
    data = []
    if not CHAT_LOGS_PATH.exists():
        print(f"Error: {CHAT_LOGS_PATH} not found. Please create the file.")
        return
        
    try:
        with CHAT_LOGS_PATH.open(mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                # Use timestamp as the unique identifier
                if 'timestamp' in row and row['timestamp']:
                    data.append(row)
                else:
                    print("Warning: A row in the chat log is missing a 'timestamp'. It will be skipped.")
    except Exception as e:
        print(f"An error occurred while loading data: {e}")
        data = []

def load_labeled_timestamps():
    """Loads timestamps of already labeled data to skip them."""
    global labeled_timestamps
    labeled_timestamps = set()
    if LABELED_AMOUNTS_PATH.exists():
        with LABELED_AMOUNTS_PATH.open(mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                if 'timestamp' in row and row['timestamp']:
                    labeled_timestamps.add(row['timestamp'])

def find_next_item():
    """Finds the next item that has not been labeled yet."""
    for item in data:
        if item['timestamp'] not in labeled_timestamps:
            return item
    return None

def write_amount(item_timestamp, amount):
    """Writes a new amount label to the labeled data CSV file."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    
    file_exists = LABELED_AMOUNTS_PATH.exists()
    file_is_empty = not file_exists or LABELED_AMOUNTS_PATH.stat().st_size == 0

    with LABELED_AMOUNTS_PATH.open(mode='a', newline='', encoding='utf-8') as file:
        # The output file's columns should match your data structure
        fieldnames = ['timestamp', 'user', 'message', 'amount']
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        
        if file_is_empty:
            writer.writeheader()
            
        # Find the original chat log entry using the timestamp
        chat_log = next((item for item in data if item['timestamp'] == item_timestamp), None)
        
        if chat_log:
            row_to_write = chat_log.copy() 
            row_to_write['amount'] = amount
            writer.writerow(row_to_write)

@app.route('/')
def index():
    load_labeled_timestamps()
    
    total_items = len(data)
    labeled_count = len(labeled_timestamps)
    progress_percentage = (labeled_count / total_items) * 100 if total_items > 0 else 0
    progress_text = f"{labeled_count} / {total_items} Labeled"

    next_item = find_next_item()
    
    return render_template(
        'label.html',
        chat_item=next_item,
        progress_percentage=progress_percentage,
        progress_text=progress_text
    )

@app.route('/label', methods=['POST'])
def save_label():
    item_timestamp = request.form['timestamp']
    amount = request.form['amount']
    
    write_amount(item_timestamp, amount)
    
    return redirect(url_for('index'))

if __name__ == '__main__':
    load_data()
    if not data:
        print("No data found. Please check data/chat_logs.csv.")
    else:
        app.run(debug=True)