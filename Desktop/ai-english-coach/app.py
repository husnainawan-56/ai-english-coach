import os
import gradio as gr
from groq import Groq

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

def check_english(text):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "You are an English coach. Correct any grammar mistakes, suggest better words, and give a confidence score out of 10. Be encouraging and friendly."
            },
            {
                "role": "user",
                "content": text
            }
        ]
    )
    return response.choices[0].message.content

app = gr.Interface(
    fn=check_english,
    inputs=gr.Textbox(placeholder="Type anything in English here..."),
    outputs=gr.Textbox(label="AI Coach Feedback"),
    title="AI English Coach 🎓",
    description="Type anything in English and get instant feedback!"
)

app.launch()