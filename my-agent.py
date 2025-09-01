import os
import sys
from dotenv import load_dotenv
from connection import config

# Load .env explicitly for safety
load_dotenv()

class Agent:
    def __init__(self, name: str, instructions: str):
        self.name = name
        self.instructions = instructions

class Runner:
    @staticmethod
    def run_sync(agent: Agent, user_input: str, run_config: dict):
        client = run_config["client"]
        model = run_config["model"]
        
        try:
            response = client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": agent.instructions},
                    {"role": "user", "content": user_input}
                ]
            )
            return type('Result', (), {'final_output': response.choices[0].message.content})()
        except Exception as e:
            return type('Result', (), {'final_output': f"Error: {str(e)}"})()

# Define agents
agents = {
    "Medical Advisor": Agent(
        name="Medical Advisor",
        instructions="You are a medical advisor. Provide information on common ailments, symptoms, and general health advice. Emphasize that you are not a substitute for a professional medical diagnosis and users should consult a doctor."
    ),
    "Fitness Coach": Agent(
        name="Fitness Coach",
        instructions="You are a fitness coach. Offer personalized workout routines, nutrition tips, and motivational support. Ask about the user's goals and current fitness level to provide tailored advice."
    ),
    "Travel Planner": Agent(
        name="Travel Planner",
        instructions="Suggest destinations, itineraries, and travel tips based on the user’s preferences, budget, and travel style. Provide information on accommodations, activities, and local culture."
    )
}

def main():
    # Check for API key
    if not os.getenv("XAI_API_KEY"):
        print(f"Error: Please set the XAI_API_KEY in your .env file with a valid xAI Grok API key from https://console.x.ai. Check file: {os.path.abspath('.env')}")
        return
    
    print("Available agents:", list(agents.keys()))
    agent_name = input("Choose an agent (e.g., Medical Advisor, Fitness Coach, Travel Planner): ")
    
    if agent_name not in agents:
        print("Invalid agent name! Please choose from the available agents.")
        return
    
    user_input = input("Enter your question or request: ")
    
    # Run the selected agent
    result = Runner.run_sync(agents[agent_name], user_input, run_config=config)
    print(f"{agent_name} Response: {result.final_output}")

if __name__ == "__main__":
    main()