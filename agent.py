import os
from prompt_toolkit import prompt
from strands import Agent
from strands.models.openai import OpenAIModel

api_key = os.environ["OPENAI_API_KEY"]

model = OpenAIModel(
  client_args={
    "api_key": api_key,
  },
  model_id="gpt-4.1"
)
agent = Agent(model=model)

while True:
  user_input = prompt("> ")
  if user_input.lower() in ["exit", "quit"]:
    break
  
  agent(user_input)
  print()