import logging
import os
import json

def setup_logging():
    """
    Configures the root logger with a file handler and a console handler.
    """
    # Create a logger for our application
    logger = logging.getLogger()
    logger.setLevel(logging.INFO) # Set the minimum logging level

    # Define the log file path
    log_dir = 'logs'
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)
    log_file = os.path.join(log_dir, 'app.log')

    # Create a file handler to save logs to a file
    file_handler = logging.FileHandler(log_file, encoding='utf-8')
    file_handler.setLevel(logging.DEBUG) # Log all messages to the file

    # Create a console handler to print logs to the console
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO) # Only show INFO and higher on the console

    # Create a formatter for the log messages
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')

    # Add the formatter to the handlers
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    # Add the handlers to the logger
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)


class JSONValidationError(Exception):
    """
    Custom exception for JSON format or key validation failures.
    """
    pass

def validate_json_with_keys(json_string, required_keys):
    """
    Validates a string to be a valid JSON object and checks if it contains
    a precise set of required keys.

    Args:
        json_string (str): The string to validate.
        required_keys (list): A list of keys that must be present and nothing more.

    Returns:
        dict: The parsed JSON object if validation is successful.

    Raises:
        JSONValidationError: If the string is not valid JSON, if it's not a
                             JSON object, or if the keys do not match the
                             required set.
    """
    # Step 1: Validate JSON format and parse to a Python object
    try:
        data = json.loads(json_string)
    except json.JSONDecodeError as e:
        logging.error(f"JSON String that is passed {json_string}")
        raise JSONValidationError(f"Invalid JSON format: {e}")

    # Step 2: Check if the parsed object is a dictionary
    if not isinstance(data, dict):
        raise JSONValidationError("JSON is not an object. Expected a dictionary.")

    # Step 3: Validate the keys
    
    # Convert lists to sets for efficient comparison
    data_keys = set(data.keys())
    required_keys_set = set(required_keys)

    # Check for missing keys
    missing_keys = required_keys_set - data_keys
    if missing_keys:
        raise JSONValidationError(f"Missing required keys: {', '.join(missing_keys)}")

    # Check for extra keys
    extra_keys = data_keys - required_keys_set
    if extra_keys:
        raise JSONValidationError(f"Unexpected extra keys found: {', '.join(extra_keys)}")

    # If all checks pass, return the parsed dictionary
    return data

