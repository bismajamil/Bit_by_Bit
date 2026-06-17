import gradio as gr
import os
from groq import Groq

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = "llama-3.3-70b-versatile"

SYSTEM = "You are BitByBit, an expert tutor and coding mentor. Explain concepts clearly with structure, real examples, and clean code when needed. Always wrap code in proper markdown code blocks with the language specified, like ```python. Be encouraging and precise."

def chat(user_msg, mode, topic, level, history):
    if not topic:
        topic = "Python dictionary"

    if mode == "Overview":
        prompt = "Explain " + topic + " at " + level + " level with examples. Use proper markdown formatting and wrap all code in ```language blocks."
    elif mode == "Deep Dive":
        prompt = "Deep dive into " + topic + " including internals, edge cases, and complexity analysis. Use proper markdown and wrap all code in ```language blocks."
    elif mode == "Problems":
        prompt = "Generate 3 practice problems for " + topic + " with hints. Use proper markdown and wrap all code in ```language blocks."
    elif mode == "Real World":
        prompt = "Show real-world usage of " + topic + " with code examples. Use proper markdown and wrap all code in ```language blocks."
    else:
        if user_msg:
            prompt = user_msg
        else:
            prompt = "Tell me about " + topic

    if user_msg:
        display_user = user_msg
    else:
        display_user = "[" + mode + "] " + topic

    # Add user message immediately
    history = history + [
        {"role": "user", "content": display_user},
        {"role": "assistant", "content": ""}
    ]

    # Stream the response token by token
    stream = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7,
        max_tokens=1200,
        stream=True
    )

    collected = ""
    for chunk in stream:
        delta = chunk.choices[0].delta.content
        if delta:
            collected += delta
            history[-1]["content"] = collected
            yield history, ""

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Inter:wght@400;500;600&display=swap');

html, body, .gradio-container, .main {
    background: #0f0f11 !important;
}

.gradio-container {
    max-width: 1080px !important;
    margin: 0 auto !important;
    padding: 24px !important;
    border-radius: 20px !important;
    border: 1px solid #252530 !important;
    font-family: 'Inter', sans-serif !important;
}

.bitbybit-header {
    text-align: center;
    padding: 18px 0 10px;
    margin-bottom: 8px;
}

.bitbybit-header h1 {
    font-family: 'Space Mono', monospace;
    font-size: 2rem;
    font-weight: 700;
    color: #00e5ff;
    margin: 0 0 6px;
}

.bitbybit-header p {
    color: #a0aec0;
    font-size: 1rem;
    margin: 0;
}

.sidebar-col {
    background: #16161e !important;
    border-radius: 16px !important;
    padding: 16px !important;
    border: 1px solid #252530 !important;
}

.sidebar-col label,
.sidebar-col label span,
.sidebar-col span,
.sidebar-col p {
    color: #e2e8f0 !important;
}

div[data-testid="chatbot"] {
    background: #0f0f11 !important;
    border: 1px solid #252530 !important;
    border-radius: 16px !important;
}

/* User bubble */
.message.user {
    background: #2563eb !important;
    color: #ffffff !important;
    border-radius: 18px 18px 6px 18px !important;
    padding: 12px 16px !important;
}
.message.user * {
    color: #ffffff !important;
}

/* Bot bubble - white background always */
.message.bot,
.bot,
[data-testid="bot"] .message,
.pending .message,
.generating .message {
    background: #ffffff !important;
    color: #111827 !important;
    border-radius: 18px 18px 18px 6px !important;
    padding: 12px 16px !important;
    border: 1px solid #dde1e7 !important;
}

.message.bot *,
.bot *,
[data-testid="bot"] .message *,
.pending .message *,
.generating .message * {
    color: #111827 !important;
}

/* Code blocks inside bot bubble */
.message.bot pre,
.message.bot code,
.bot pre,
.bot code {
    background: #1e1e2e !important;
    color: #cdd6f4 !important;
    padding: 10px 14px !important;
    border-radius: 8px !important;
    font-family: 'Space Mono', monospace !important;
    font-size: 13px !important;
    overflow-x: auto !important;
    border: 1px solid #313244 !important;
    display: block !important;
    white-space: pre !important;
}

.message.bot pre *,
.message.bot code *,
.bot pre *,
.bot code * {
    color: #cdd6f4 !important;
    white-space: pre !important;
}

/* Inline code */
.message.bot p code,
.bot p code {
    background: #2d2d3f !important;
    color: #89b4fa !important;
    padding: 2px 6px !important;
    border-radius: 4px !important;
    font-size: 13px !important;
    white-space: normal !important;
}

/* Fix paragraph spacing in bot bubble */
.message.bot p {
    margin: 6px 0 !important;
    line-height: 1.6 !important;
}

.message.bot ul,
.message.bot ol {
    padding-left: 20px !important;
    margin: 6px 0 !important;
}

.message.bot li {
    margin: 4px 0 !important;
    line-height: 1.5 !important;
}

.message.bot h1,
.message.bot h2,
.message.bot h3 {
    margin: 10px 0 6px !important;
    font-weight: 700 !important;
}

textarea, input[type="text"] {
    background: #16161e !important;
    color: #f0f0f0 !important;
    border: 1px solid #2a2a3a !important;
    border-radius: 10px !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 14px !important;
}

textarea:focus, input[type="text"]:focus {
    border-color: #00e5ff !important;
    outline: none !important;
    box-shadow: 0 0 0 2px rgba(0,229,255,0.15) !important;
}

textarea::placeholder, input::placeholder {
    color: #555570 !important;
}

button {
    border-radius: 10px !important;
    font-family: 'Inter', sans-serif !important;
    font-weight: 500 !important;
}

button.primary, .gr-button-primary {
    background: #00e5ff !important;
    color: #0a0a0f !important;
    font-weight: 700 !important;
    border: none !important;
}

button.secondary, .gr-button-secondary {
    background: #1e1e2a !important;
    color: #a0aec0 !important;
    border: 1px solid #2a2a3a !important;
}

.gr-markdown, .gr-markdown p,
.gr-markdown h1, .gr-markdown h2,
.gr-markdown h3, .gr-markdown span {
    color: #e2e8f0 !important;
}

::-webkit-scrollbar { width: 6px; height: 6px; }
::-webkit-scrollbar-track { background: #0f0f11; }
::-webkit-scrollbar-thumb { background: #2a2a3a; border-radius: 4px; }
::-webkit-scrollbar-thumb:hover { background: 00e5ff; }

footer { display: none !important; }
"""

with gr.Blocks(title="BitByBit AI") as demo:

    gr.HTML("""
    <div class="bitbybit-header">
        <h1>⚡ BitByBit AI</h1>
        <p>Learn anything, one bit at a time.</p>
    </div>
    """)

    with gr.Row():

        with gr.Column(scale=1, min_width=240, elem_classes="sidebar-col"):
            gr.HTML('<p style="color:#00e5ff;font-weight:700;font-size:0.95rem;margin:0 0 10px;">🧭 Learning Mode</p>')
            mode = gr.Radio(
                ["Overview", "Deep Dive", "Problems", "Real World", "Ask Anything"],
                value="Overview",
                label=""
            )
            topic = gr.Textbox(
                label="Topic",
                placeholder="e.g. Recursion, Neural Networks..."
            )
            level = gr.Dropdown(
                ["beginner", "intermediate", "advanced"],
                value="beginner",
                label="Level"
            )
            start_btn = gr.Button("Start Learning", variant="primary")
            clear_btn = gr.Button("Clear Chat", variant="secondary")

        with gr.Column(scale=3):
            chatbot = gr.Chatbot(
                height=490,
                show_label=False,
                render_markdown=True
            )
            with gr.Row():
                user_input = gr.Textbox(
                    placeholder="Ask anything...",
                    label="",
                    scale=5
                )
                send_btn = gr.Button("Send", variant="primary", scale=1)

    send_btn.click(
        chat,
        inputs=[user_input, mode, topic, level, chatbot],
        outputs=[chatbot, user_input]
    )

    user_input.submit(
        chat,
        inputs=[user_input, mode, topic, level, chatbot],
        outputs=[chatbot, user_input]
    )

    start_btn.click(
        chat,
        inputs=[gr.Textbox(value="", visible=False), mode, topic, level, chatbot],
        outputs=[chatbot, user_input]
    )

    clear_btn.click(lambda: [], None, chatbot)

demo.launch(css=CSS)