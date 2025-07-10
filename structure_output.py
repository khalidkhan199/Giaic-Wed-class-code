
from agents import Agent, Runner , OpenAIChatCompletionsModel, RunConfig, handoff, RunContextWrapper, HandoffInputData, function_tool
from openai import AsyncOpenAI
from pydantic import BaseModel


class WeatherAnswer(BaseModel):
  location: str
  temperature_c: float
  summary: str


class UserInfo(BaseModel):
   name: str 
   age: int 


   

@function_tool
def fetch_weather(wrapper: RunContextWrapper ,location: str) -> str:
    """
    Fetches the weather for a given location.
    """
    # Simulated weather data
    print("context:", wrapper.context)
    return f"The weather in {location} is sunny with a temperature of 25°C. and user name is {wrapper.context.name} and age is {wrapper.context.age}"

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

simple_agent =Agent(
    name='Simple Agent',
    instructions='Use the fetch_weather tool with WeatherAnswer schema.',
    tools=[fetch_weather],
    # output_type=WeatherAnswer
)


user_obj = UserInfo(name='John Doe', age=30)

# print("User Info:", user_obj)

result = Runner.run_sync(simple_agent, 'what is the weather in karachi',run_config=config,context=user_obj)
print("type>>>>",type(result.final_output))
print(result.final_output)