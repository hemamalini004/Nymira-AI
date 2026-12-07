
import os
from dotenv import load_dotenv
from gradio_client import Client
from PIL import Image

load_dotenv()

SPACE_ID = "hysts/SDXL"
HF_TOKEN = os.getenv("HF_API_TOKEN")

client = Client(
    SPACE_ID,
    hf_token=HF_TOKEN,
    verbose=False
)

def generate_image(prompt):
    result = client.predict(
        prompt,
        api_name="/predict"
    )

    image = Image.open(result).copy()
    return image
