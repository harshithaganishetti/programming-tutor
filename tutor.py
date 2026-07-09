import gradio as gr
from google import genai
import os

API_KEY = "YOUR_GEMINI_API_KEY"

client = genai.Client(api_key="GEMINI_API_KEY")

def tutor(question):

    prompt = f"""
You are an expert Programming Tutor.

Rules:
1. Explain concepts simply.
2. Give examples.
3. Generate code if required.
4. Debug code.
5. Mention time complexity whenever applicable.
6. Be beginner friendly.

Student Question:
{question}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text


demo = gr.Interface(
    fn=tutor,
    inputs=gr.Textbox(
        lines=5,
        placeholder="Ask any programming question..."
    ),
    outputs=gr.Markdown(),
    title="AI Programming Tutor",
    description="Ask coding questions, debug programs, learn algorithms, and more."
)

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", 7860))
    )