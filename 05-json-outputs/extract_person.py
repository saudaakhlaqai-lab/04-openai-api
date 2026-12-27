from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
client = OpenAI()
text = """ Rahul is 15 years old and lives in Delhi."""
response = client.chat.completions.create(
    model = "gpt-4o-mini",
    messages = [
        {"role":"user", "content": f"""Extract the person's name, age and city from the {text}
          Return only the valid JSON 
          field:
          name : string 
          age : integer 
          city : string
          """}
    ]
)
print (response.choices[0].message.content)