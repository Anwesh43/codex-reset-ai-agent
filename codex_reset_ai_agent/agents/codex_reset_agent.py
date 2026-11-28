from pydantic_ai import Agents 
from tools.codex_reset_tools import getTools 
from prompts.codex_reset_prompt import SYSTEM_PROMPT

agent = Agent(
    system_prompt = SYSTEM_PROMPT,
    tools = getTools(),
    model = 'openai:gpt-5.2'
)

async def queryCodexReset(prompt : str):
    async with agent.run_stream(prompt) as result:
        async for token in result.stream_text(delta=True):
            print(token, end = '')