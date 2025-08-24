import csv
import json
import logging
from llm_inference import generate_llm_response
from utils import setup_logging, validate_json_with_keys

setup_logging()
logger = logging.getLogger(__name__)

MODEL_NAME = "Qwen/Qwen3-0.6B"
AMOUNT_PROMPT = 1
DEFAULT_PROMPT = "Given text message : 'Hello, how are you?', what do you think of the message...?"
CREDIT_OR_DEBIT_PROMPT = "Given text message : 'I would like to withdraw $100 from my account.', what do you think of the message...?"


# Open the CSV file in read mode ('r')
with open('./chat_logs.csv', 'r', newline='', encoding='utf-8') as file:
    # Create a CSV reader object
    csv_reader = csv.reader(file)

    header = next(csv_reader)
    # Iterate over each row in the CSV file
    for row in csv_reader:
        _, _, message = row

        PROMPT = f"Given text message : '{message}', what is the amount deducted from this account ...? Just give me the number in json format like this: {{'amount': 100}}. The json shouldn't have anything in front or back it need to start with curly braces and end with curly braces."
        thinking_content, response = generate_llm_response(MODEL_NAME, PROMPT)

        # Check if the function returned a valid response
        if thinking_content is not None and response is not None:
            # print("Thinking content:", thinking_content)
            logger.info("\nContent: %s", response)
            response = validate_json_with_keys(response, ['amount'])
            logger.info("Given message: %s", message)
            logger.info(f"Validation successful! and amount is {response['amount']}")
        else:
            logger.warning("Failed to generate a response.")
        
        logger.info("\n" + "="*50 + "\n")
