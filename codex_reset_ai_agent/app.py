from agents.codex_reset_agent import queryCodexReset
import sys 
import asyncio 

if __name__ == "__main__" and len(sys.argv) > 1:
    prompt = " ".join(sys.argv[1:])
    asyncio.run(queryCodexReset(prompt=prompt))