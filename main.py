from connection import setup_api_key, get_model

def run_hello_world_agent():
    """
    Main function to run the "Hello World" agent.
    """
    try:
        # 1. Configure the API key
        setup_api_key()

        # 2. Get the model instance
        model = get_model(model_name='gemini-1.5-flash')

        # 3. Send the prompt to the model and get a response
        prompt = "What's the best way to say 'Hello World'?"
        print(f"Sending prompt: '{prompt}'")
        response = model.generate_content(prompt)

        # 4. Print the model's response
        print("\nGemini's response:")
        print(response.text)

    except ValueError as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    run_hello_world_agent()