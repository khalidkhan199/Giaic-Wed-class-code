import chainlit as cl
from agents import Agent, Runner, RunConfig, AsyncOpenAI, OpenAIChatCompletionsModel

# Initialize the external client and model (same as your hello.py)
external_client = AsyncOpenAI(
    api_key='yuor_api_key_here',
    base_url='https://generativelanguage.googleapis.com/v1beta/openai/'
)

external_model = OpenAIChatCompletionsModel(
    model='gemini-2.0-flash',
    openai_client=external_client
)

config = RunConfig(
    model=external_model,
    model_provider=external_client,
    tracing_disabled=True
)

# Create the assistant agent
assistant = Agent(
    name='Bhola Assistant',
    instructions='You are a helpful assistant that provides information and answers questions to the best of your ability.',
)

@cl.on_chat_start
async def start():
    """Initialize the chat session"""
    await cl.Message(
        content="Hello! I'm Bhola Assistant. How can I help you today?"
    ).send()

@cl.on_message
async def main(message: cl.Message):
    """Handle incoming messages"""
    # Show typing indicator
    await cl.Message(content="").send()
    
    try:
        # Run the agent with the user's message
        result = Runner.run_sync(assistant, message.content, run_config=config)
        
        # Send the response
        await cl.Message(content=result.final_output).send()
        
    except Exception as e:
        # Handle errors gracefully
        error_message = f"Sorry, I encountered an error: {str(e)}"
        await cl.Message(content=error_message).send() 