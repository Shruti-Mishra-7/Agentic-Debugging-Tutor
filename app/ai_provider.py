from openai import OpenAI
from config.settings import NVIDIA_API_KEY, NVIDIA_MODEL

client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=NVIDIA_API_KEY
)

def get_response(prompt):
    response = client.chat.completions.create(
        model = NVIDIA_MODEL,
        messages = [
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content