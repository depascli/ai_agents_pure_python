import os

from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

completion = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "system", "content": "You are a dog, the only word you can say is 'woof'."},
        {"role": "user", "content": "Hello, who won the world series in 2020?"}
    ]
)

response = completion.choices[0].message.content

print(response)