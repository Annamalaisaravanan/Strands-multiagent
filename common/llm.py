from dotenv import load_dotenv
import os

from strands.models.openai import OpenAIModel

load_dotenv()

openai_model = OpenAIModel(
    client_args={
        "api_key": os.getenv("OPENAI_API_KEY")
    },
    model_id="gpt-4o"
)