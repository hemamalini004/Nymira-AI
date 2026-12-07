
from gradio_client import Client
from PIL import Image

SPACE_ID = "hysts/SDXL"

client = Client(SPACE_ID, verbose=False)


def generate_image(prompt):
    result = client.predict(
        prompt,
        api_name="/predict"
    )

    image = Image.open(result).copy()

    return image
