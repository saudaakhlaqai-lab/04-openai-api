# This is a sample of poor prompt engineering. The prompt is vague and does not provide enough context for the model to generate a useful response.
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()
response = client.reponses.create(
    model = "gpt-4.1-mini",
    input = "Summarize this meeting."
)
print(response.output_text)

# This is a sample of good prompt engineering.The prompt is clear and provides enough context for the model to generate a useful response.
from dotenv import load_dotenv 
from openai import OpenAI
load_dotenv()
client = OpenAI()
response = client.responses.create(
    model = "gpt-4.1-mini",
    input = """Summarize the meeting pick out the key points and action items.
    The meeting was about a new product launch and the team discussed the marketing strategy, 
    budget allocation and timeline for the launch. Write it in clear points and in 100 words .
    """
)