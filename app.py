from connection import setup_api_key, get_model
import sys

def run_conversational_agent():
    """
    Main function to run a conversational agent.
    """
    try:
        # 1. Configure the API key
        setup_api_key()

        # 2. Get the generative model
        model = get_model(model_name='gemini-1.5-flash')

        # 3. Create a chat session
        chat = model.start_chat(history=[])

        print("\nConversational Agent is ready. Type 'exit' to quit.")
        print("-" * 30)

        # 4. Main conversation loop
        while True:
            # Get user input
            user_input = input("You: ")
            if user_input.lower() == 'exit':
                print("Ending chat session. Goodbye! 👋")
                break

            # Send the message to the chat session
            response = chat.send_message(user_input)

            # Print the model's response
            print(f"Gemini: {response.text}")

    except ValueError as e:
        print(f"An error occurred: {e}", file=sys.stderr)
    except Exception as e:
        print(f"An unexpected error occurred: {e}", file=sys.stderr)

if __name__ == "__main__":
    run_conversational_agent()