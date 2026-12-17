from openai import OpenAI
from context import TWIN_SYSTEM_PROMPT
# from tools import tools, handle_tool_calls
from styles import CSS, JS, EXAMPLES
from dotenv import load_dotenv
import gradio as gr
import os

load_dotenv(override=True)

MODEL_NAME = "gemini-3.5-flash-lite"

openai = OpenAI(base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    api_key=os.getenv("GOOGLE_API_KEY"))

system = [{"role": "system", "content": TWIN_SYSTEM_PROMPT}]


def chat(message, history):
    messages = system + history + [{"role": "user", "content": message}]
    response = openai.chat.completions.create(model=MODEL_NAME, messages=messages)
    # while response.choices[0].finish_reason == "tool_calls":
    #     message = response.choices[0].message
    #     tool_calls = message.tool_calls
    #     results = handle_tool_calls(tool_calls)
    #     messages.append(message)
    #     messages.extend(results)
    #     response = openai.chat.completions.create(model=MODEL_NAME, messages=messages, tools=tools)
    return response.choices[0].message.content


if __name__ == "__main__":
    gr.ChatInterface(
        chat,
        examples=EXAMPLES,
        cache_examples=False,
        title="Dijital İkizim",
        description="Bu chatbot, profesyonel deneyimlerim ve yeteneklerim hakkında soruları yanıtlamak için geliştirilmiştir.İletişim bilgisi toplama ve bildirim özellikleri bu demoda devre dışıdır.",
        chatbot=gr.Chatbot(show_label=False),
    ).launch(css=CSS, js=JS, theme=gr.themes.Base())
