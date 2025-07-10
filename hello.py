from agents import Agent, Runner , RunConfig,AsyncOpenAI, OpenAIChatCompletionsModel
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
assistance  = Agent(
    name='Bhola Assistant',
    instructions='You are a helpful assistant that provides information and answers questions to the best of your ability.',
)

result = Runner.run_sync(assistance,'hi how are you?',run_config=config) 
print(result.final_output)