from torch import device
from transformers import AutoModelForCausalLM, AutoTokenizer

GENERATION_CONFIG = {
    "temperature": 0.7,
    "do_sample": True,
    "max_new_tokens": 32768,
    "num_return_sequences": 1,
}

def generate_llm_response(model_name: str, prompt: str):
    """
    Generates a response from a specified large language model, separating
    the 'thinking' content from the main content.

    Args:
        model_name (str): The name of the model to load from Hugging Face.
        prompt (str): The user's input prompt for the model.

    Returns:
        tuple: A tuple containing the thinking content (str) and the main content (str).
               Returns (None, None) if an error occurs.
    """
    try:
        # Load the tokenizer and the model
        tokenizer = AutoTokenizer.from_pretrained(model_name)
        model = AutoModelForCausalLM.from_pretrained(
            model_name,
            torch_dtype="auto",
            device_map="auto",
            # cache_dir="./.cache"
        )

        # Explicitly move the model to the CPU
        # device = "cpu"
        # model.to(device)

        # Prepare the model input
        messages = [{"role": "user", "content": prompt}]
        text = tokenizer.apply_chat_template(
            messages,
            tokenize=False,
            add_generation_prompt=True,
            enable_thinking=True
        )
        model_inputs = tokenizer([text], return_tensors="pt").to(model.device)

        # Conduct text completion
        generated_ids = model.generate(
            **model_inputs,
            **GENERATION_CONFIG
        )
        output_ids = generated_ids[0][len(model_inputs.input_ids[0]):].tolist()

        # Parsing thinking content
        try:
            # Find the index of the </think> token (151668) from the end
            # The token ID for '</think>' can vary, so it's a good practice to use
            # tokenizer.encode('</think>', add_special_tokens=False)[0] to be safe.
            think_end_token_id = tokenizer.encode('</think>', add_special_tokens=False)[0]
            index = len(output_ids) - output_ids[::-1].index(think_end_token_id)
        except ValueError:
            index = 0

        thinking_content = tokenizer.decode(output_ids[:index], skip_special_tokens=True).strip()
        content = tokenizer.decode(output_ids[index:], skip_special_tokens=True).strip()

        return thinking_content, content

    except Exception as e:
        print(f"An error occurred: {e}")
        return None, None