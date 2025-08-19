import os

from mcp import StdioServerParameters, stdio_client
from prompt_toolkit import prompt
from strands import Agent
from strands.models.openai import OpenAIModel
from strands.tools.mcp import MCPClient

api_key = os.environ["OPENAI_API_KEY"]

model = OpenAIModel(
  client_args={
    "api_key": api_key,
  },
  model_id="gpt-4.1"
)
agent = Agent(model=model)

fetch_mcp_client = MCPClient(
  lambda: stdio_client(
    StdioServerParameters(
      command="docker",
      args=["run", "-i", "--rm", "mcp/fetch"]
    )
  )
)

seq_think_mcp_client = MCPClient(
  lambda: stdio_client(
    StdioServerParameters(
      command="docker",
      args=["run", "-i", "--rm", "mcp/sequentialthinking"]
    )
  )
)

with fetch_mcp_client, seq_think_mcp_client:
  tools = (
    fetch_mcp_client.list_tools_sync()
    + seq_think_mcp_client.list_tools_sync()
  )
  agent = Agent(model=model, tools=tools)
  while True:
    user_input = prompt("> ")
    if user_input.lower() in ["exit", "quit"]:
      break
    
    agent(user_input)
    print()