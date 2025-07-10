from agents import Agent, Runner , OpenAIChatCompletionsModel, RunConfig, handoff, RunContextWrapper, HandoffInputData, function_tool
from openai import AsyncOpenAI
external_client = AsyncOpenAI(
    api_key='yuor_api_key_here',
    base_url='https://generativelanguage.googleapis.com/v1beta/openai/'
)
external_model = OpenAIChatCompletionsModel(
    model = 'gemini-2.0-flash',
    openai_client=external_client
)
config = RunConfig(
    model = external_model,
    model_provider=external_client,
    tracing_disabled=True
)

Nextjs_Agent = Agent(
    name='Nextjs Assistant',
    instructions='You are a helpful assistant that provides information and answers questions to the best of your ability.',
)

Pyhton_Agent = Agent(
    name='Python Assistant',
    instructions='You are a helpful assistant that provides information and answers questions to the best of your ability.',
)

async def on_handoff(ctx: RunContextWrapper[None]):
    print(f"Nextjs handoff triggered with context")



def handoff_input_filter(inputData:HandoffInputData):

    return HandoffInputData(
        input_history=inputData.input_history,
        pre_handoff_items=inputData.pre_handoff_items,
        new_items=inputData.new_items,
    )

handoff_obj = handoff(
    agent=Nextjs_Agent,
    on_handoff=on_handoff,
    input_filter=handoff_input_filter,
    
)


@function_tool  
async def fetch_weather(location: str) -> str:
    """Fetch the weather for a given location.

    Args:
        location: The location to fetch the weather for.
    """
    print("location>>>>",location)
    # In real life, we'd fetch the weather from a weather API
    return "Rainy and cloudy with a chance of meatballs in " + location

Triage_Agent = Agent(
    name='Triage Assistant',
    instructions='You are helpful assistant that navigates between Nextjs and Python agents to provide the best response based on the query.',
    # handoffs=[handoff_obj,Pyhton_Agent],
    tools=[fetch_weather]
)

# result = Runner.run_sync(Triage_Agent,'I want to get help regarding Nextjs routing',run_config=config)
result = Runner.run_sync(Triage_Agent,'what is weather today in karachi?',run_config=config)

print('final output',result.final_output)

# print('current agent',result.last_agent)