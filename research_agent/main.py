from pydantic_ai import Agent
import asyncio
import logfire
from dotenv import load_dotenv
import time
from tools import web_search, get_date_time, duck_search

# Load environment variables
load_dotenv(override=True)

# Configure logfire for monitoring
logfire.configure()
logfire.instrument_pydantic_ai()

# Use Gemini 2.0 Flash (available model for Google AI Studio)
model = "gemini-2.0-flash"

# Create the research agent with tools
agent = Agent(
    model,
    system_prompt="""You are an expert research assistant focused on gathering, analyzing, and presenting information.
    
    Your capabilities:
    - 🔍 Search the web for current information, facts, and research using web_search and duck_search
    - 📅 Provide current date and time information
    
    When conducting research:
    1. Use web_search  and duck_search to find information on topics you need to research
    2. Synthesize information from multiple searches if needed
    3. Provide clear, well-organized summaries with key findings
    4. Cite sources when available
    
    Example workflow for "research Python and save it":
    1. Call web_search("Python programming") and duck_search("Python programming")
    2. Prepare detailed summary with findings
    4. Respond to user with the summary 
    
    Always be thorough, accurate, and cite your sources when possible.
    """,
    tools=[web_search, duck_search, get_date_time]
)

time.sleep(1)


async def main():
    """Main function to run the research agent"""
    message_history = []  # Initialize empty message history
    
    print("=" * 70)
    print("🔬 RESEARCH AGENT - Powered by Gemini 2.0 Flash")
    print("=" * 70)
    print("I can help you research any topic using web search!")
    print("\nAvailable capabilities:")
    print("  🔍 Web search for information and facts")
    print("  📅 Get current date and time")
    print("\nType 'exit', 'quit', or 'bye' to end the session.")
    print("=" * 70)
    print()

    while True:
        try:
            message = input("You: ")
            
            if message.lower() in ["exit", "quit", "bye"]:
                print("\n👋 Goodbye! Happy researching!")
                break
            
            if not message.strip():
                continue

            # Run agent with message history for context
            response = await agent.run(message, message_history=message_history)
            print(f"\n🤖 Agent:\n{response.output}\n")

            # Update message history to maintain conversation context
            message_history = response.all_messages()
            
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye! Happy researching!")
            break
        except Exception as e:
            print(f"\n❌ Error: {str(e)}\n")
            logfire.error(f"Error in main loop: {str(e)}")

if __name__ == "__main__":
    asyncio.run(main())
