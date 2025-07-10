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

NextJS_Agent = Agent(
    name='NextJS Assistant',
    instructions='You are a helpful assistant that provides information and answers questions to the best of your ability.',
)

Python_Agent = Agent(
    name='Python Assistant',
    instructions='You are a helpful assistant that provides information and answers questions to the best of your ability.',
)

triage_agent = Agent(
    name='Triage Assistant',
    instructions='you are a triage agent you will navigate the user to the right agent based on the user query. If the user query is related to NextJS, you will handoff to NextJS Agent, if it is related to Python, you will handoff to Python Agent.',
    handoffs=[NextJS_Agent, Python_Agent],
)

result = Runner.run_sync(triage_agent, 'hi how are you?', run_config=config)
print(result.final_output)



