
from agents import Agent, Runner , OpenAIChatCompletionsModel, RunConfig, handoff, RunContextWrapper, HandoffInputData, function_tool
from openai import AsyncOpenAI
from typing_extensions import TypedDict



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

@function_tool(
        name_override='mosam_btao',
        description_override='fetch weather '
)  
async def fetch_weather(city:str) -> str:
    
    """Fetch the weather for a given location.

    Args:
        city: The city to fetch the weather for.
    """
    print('running fetch_weather tool...')
    # In real life, we'd fetch the weather from a weather API
    return f"weather sunny in {city}"


@function_tool
def get_sum(a:int,b:int) -> int:
    print('running get_sum tool...')
    return a+b


agent  = Agent(
    name='Nextjs Assistant',  
      instructions='You are a helpful assistant that provides information and answers questions to the best of your ability.',
      tools=[fetch_weather,get_sum]
        )


for tool in agent.tools:

        print(tool.name)
   
# print('tools:>  ',agent.tools)
result = Runner.run_sync(agent,'what is the weater in karachi',run_config=config)
print(result.final_output)
