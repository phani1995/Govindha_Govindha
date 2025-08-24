import re
import csv
import logging
from pathlib import Path
from utils import setup_logging
from constants import INPUT_CHAT_FILE, OUTPUT_CSV_PATH, USERS

setup_logging()
logger = logging.getLogger(__name__)

def parse_chat_file(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            file_content = f.read()

        date_time_name_regex = r'(\[\d{2}/\d{2}/\d{2}, \d{2}:\d{2}:\d{2}\])\s'
        parts = re.split(date_time_name_regex, file_content)

        # Process the 'parts' list as shown in the example above.
        logs = []
        for i in range(1, len(parts), 2):
            if parts[i] and parts[i+1]: # Ensure both parts exist
                timestamp = parts[i].strip()
                message = parts[i+1].strip()
                message_list = message.split(':', 1)

                assert len(message_list) == 2, f"Log entry does not contain a valid user and message: {message}"
                assert message_list[0] in USERS, f"Unknown user found: {message_list[0]}"

                logs.append({
                    'timestamp': timestamp,
                    'user': message_list[0],
                    'message': message_list[1],
                })

        # Do something with the separated logs
        for log in logs:
            logger.info(f"New Log Entry at {log['timestamp']}, by {log['user']}, the message is {log['message']}")

    except FileNotFoundError:
        logger.error(f"Error: The file '{file_path}' was not found.")
    except Exception as e:
        logger.error(f"An unexpected error occurred: {e}")

    return logs



def write_logs_to_csv(logs, output_csv_path):
    if logs:
        # Define the fieldnames (column headers) for the CSV file
        fieldnames = ['timestamp', 'user', 'message']
        
        try:
            # Open the output CSV file in write mode ('w')
            # Use newline='' to prevent blank rows from being added
            with open(output_csv_path, 'w', newline='', encoding='utf-8') as csvfile:
                # Create a DictWriter object
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                # Write the header row
                writer.writeheader()
                
                # Write all the data rows
                writer.writerows(logs)

            logger.info(f"Successfully wrote {len(logs)} log entries to '{output_csv_path}'.")

        except IOError as e:
            logger.error(f"An I/O error occurred while writing to CSV: {e}")
        except Exception as e:
            logger.error(f"An unexpected error occurred while writing to CSV: {e}")

    else:
        logger.warning("No log entries were found to write to CSV.")



if __name__ == "__main__":
    # --- Step 1: Read and Parse the File ---
    logs = parse_chat_file(INPUT_CHAT_FILE)

    # --- Step 2: Write the Parsed Data to a CSV File ---
    write_logs_to_csv(logs, OUTPUT_CSV_PATH)