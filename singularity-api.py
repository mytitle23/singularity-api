from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI

app = FastAPI()
client = OpenAI(api_key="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")

class InputData(BaseModel):
    user_profile: dict = {}
    personality_answers: dict

@app.post("/generate-singularity-game")
def generate_game(data: InputData):

    prompt = f"""
    Analyze this personality data and generate:
    1) personality snapshot
    2) game title
    3) 20 questions in 4 categories

    DATA:
    {data.dict()}
    """

    response = client.chat.completions.create(
        model="gpt-5",
        messages=[
            {"role": "system", "content": "You are Singularity."},
            {"role": "user", "content": prompt}
        ],
        response_format={"type": "json_object"}
    )

    return response.choices[0].message.content