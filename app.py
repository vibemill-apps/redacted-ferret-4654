import os
import requests
from PIL import Image
from io import BytesIO
import gradio as gr
from openai import OpenAI

def generate_poster(description):
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "set OPENAI_API_KEY in this Space's secrets to enable inference"
    try:
        client = OpenAI(api_key=api_key)
        # Build a detailed prompt for DALL-E to generate a print-ready poster
        prompt = (
            f"Design a print-ready event poster for: {description}. "
            "Make it visually appealing, professional, with event details clearly presented. "
            "Use vibrant colors and relevant imagery. Do not include any text that might be inaccurate; "
            "the poster should be a template with placeholder text."
        )
        response = client.images.generate(
            model="dall-e-3",
            prompt=prompt,
            size="1024x1024",
            quality="standard",
            n=1,
        )
        image_url = response.data[0].url
        # Download image and return as PIL
        img_response = requests.get(image_url)
        img_response.raise_for_status()
        image = Image.open(BytesIO(img_response.content))
        return image
    except Exception as e:
        return f"Error generating poster: {str(e)}"

def main():
    with gr.Blocks(title="PosterMill") as demo:
        gr.Markdown(
            "# PosterMill\nGenerate print-ready event posters from one-line descriptions. "
            "Built for club leaders and RAs."
        )
        inp = gr.Textbox(
            label="Event Description",
            placeholder="e.g., indie rock night Thursday at the Rat"
        )
        btn = gr.Button("Generate Poster")
        out = gr.Image(label="Your Poster", type="pil")
        examples = gr.Examples(
            examples=[
                "indie rock night Thursday at the Rat",
                "Data Science Hackathon - March 5th",
                "Campus Career Fair - Networking with 50+ companies",
                "Acoustic Open Mic Night - Coffeehouse",
                "Spring Festival - Live bands, food trucks, games",
            ],
            inputs=inp,
        )
        btn.click(fn=generate_poster, inputs=inp, outputs=out)
    demo.launch()

if __name__ == "__main__":
    main()
# recheck this
# adjust
# nudge
# not sure why
# tweak
# adjust
