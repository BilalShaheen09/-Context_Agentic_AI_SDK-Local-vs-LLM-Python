from agents import Agent, Runner
from connection import config
import asyncio

# Sirf LLM context: instructions dey rahy hain agent ko
agent = Agent(
    name="PoliteAssistant",
    instructions="User ka naam Bilal Shaheen hai. Hamesha polite raho aur har jawab mein 'Bilal Shaheen' keh ker bulao."
)

async def main():
    result = await Runner.run(
        starting_agent=agent,
        input="Who is the founder of Pakistan?",
        run_config=config # Ye bhi LLM context hai
    )

    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())    