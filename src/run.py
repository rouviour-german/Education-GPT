"""
EduGPT — Your AI-Powered Personal Instructor
=============================================
Designed with CAMEL multi-agent architecture + LangChain + OpenAI GPT.
Launch: python src/run.py
"""

import os
import time

import gradio as gr
from generating_syllabus import generate_syllabus
from teaching_agent import teaching_agent

# ── Load API key from .env file ──────────────────────────────────────────────
with open(".env", "r") as f:
    env_file = f.readlines()
envs_dict = {
    key.strip("'"): value.strip("\n")
    for key, value in [(i.split("=")) for i in env_file]
}
os.environ["OPENAI_API_KEY"] = envs_dict["OPENAI_API_KEY"]

# ── Custom CSS for a premium look ────────────────────────────────────────────
custom_css = """
    #title-header {
        text-align: center;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 2.5em;
        font-weight: 900;
        margin-bottom: 0.2em;
    }
    #subtitle {
        text-align: center;
        color: #888;
        font-size: 1em;
        margin-bottom: 1.5em;
    }
"""

# ── Gradio App ───────────────────────────────────────────────────────────────
with gr.Blocks(
    css=custom_css,
    title="EduGPT — Your AI Instructor",
    theme=gr.themes.Soft(
        primary_hue="violet",
        secondary_hue="purple",
        neutral_hue="slate",
    ),
) as demo:

    # Header
    gr.HTML("""
        <div style="text-align:center; padding: 20px 0 10px 0;">
            <h1 style="
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                font-size: 2.8em;
                font-weight: 900;
                margin: 0;
            ">🎓 EduGPT</h1>
            <p style="color: #888; font-size: 1.1em; margin-top: 8px;">
                Your AI-Powered Personal Instructor — Available 24/7, Infinitely Patient
            </p>
            <hr style="border: none; border-top: 1px solid #e0e0e0; margin: 16px auto; width: 60%;">
        </div>
    """)

    with gr.Tab("📋 Build Your Syllabus"):

        gr.Markdown(
            """
            ### Step 1 — Choose Your Topic
            Enter any subject you want to master. EduGPT's multi-agent system will
            design a **personalized syllabus** just for you in seconds.
            """
        )

        with gr.Row():
            with gr.Column(scale=3):
                text_input = gr.Textbox(
                    label="🔍 What do you want to learn today?",
                    placeholder="e.g. Machine Learning, Quantum Physics, React.js, Stock Market...",
                    lines=2,
                )
            with gr.Column(scale=1):
                text_button = gr.Button(
                    "🚀 Generate My Syllabus",
                    variant="primary",
                    size="lg",
                )

        text_output = gr.Textbox(
            label="📖 Your Personalized Syllabus",
            placeholder="Your custom course syllabus will appear here...",
            lines=15,
            show_copy_button=True,
        )

        gr.Markdown(
            "*⏳ Syllabus generation takes ~20–40 seconds as AI agents collaborate to design your curriculum.*"
        )

        def perform_task(input_text):
            """Generate a personalized syllabus and seed the instructor agent."""
            if not input_text.strip():
                return "⚠️ Please enter a topic to get started!"
            task = "Generate a course syllabus to teach the topic: " + input_text
            syllabus = generate_syllabus(input_text, task)
            teaching_agent.seed_agent(syllabus, task)
            return syllabus

        text_button.click(perform_task, text_input, text_output)

    with gr.Tab("🎓 Chat With Your Instructor"):

        gr.Markdown(
            """
            ### Step 2 — Start Learning
            Your instructor is fully briefed on your personalized syllabus.
            Ask questions, request examples, or simply say **"Let's begin!"**
            """
        )

        chatbot = gr.Chatbot(
            label="EduGPT Instructor",
            height=480,
            bubble_full_width=False,
            show_copy_button=True,
            avatar_images=(
                None,
                "https://api.dicebear.com/7.x/bottts/svg?seed=EduGPT&backgroundColor=b6e3f4",
            ),
        )

        with gr.Row():
            msg = gr.Textbox(
                label="",
                placeholder="💬 Ask your instructor anything... (Press Enter to send)",
                scale=5,
                container=False,
            )
            send_btn = gr.Button("Send ➤", variant="primary", scale=1)
            clear = gr.Button("🗑️ Clear", scale=1, variant="secondary")

        def user(user_message, history):
            """Process user input and append to history."""
            if not user_message.strip():
                return "", history
            teaching_agent.human_step(user_message)
            return "", history + [[user_message, None]]

        def bot(history):
            """Stream the instructor's response character by character."""
            bot_message = teaching_agent.instructor_step()
            # Remove the internal turn marker before displaying
            display_message = bot_message.replace("<END_OF_TURN>", "").strip()
            history[-1][1] = ""
            for character in display_message:
                history[-1][1] += character
                time.sleep(0.02)
                yield history

        msg.submit(user, [msg, chatbot], [msg, chatbot], queue=False).then(
            bot, chatbot, chatbot
        )
        send_btn.click(user, [msg, chatbot], [msg, chatbot], queue=False).then(
            bot, chatbot, chatbot
        )
        clear.click(lambda: None, None, chatbot, queue=False)

    # Footer
    gr.HTML("""
        <div style="text-align:center; padding: 20px 0 5px 0; color: #aaa; font-size: 0.85em;">
            Built with ❤️ using LangChain + OpenAI GPT &nbsp;|&nbsp;
            <a href="https://github.com/wajiz/EduGPT" style="color: #667eea;">GitHub</a>
        </div>
    """)

# ── Launch ───────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    demo.queue().launch(
        debug=True,
        share=True,
        server_name="0.0.0.0",
        server_port=7860,
        show_error=True,
        favicon_path=None,
    )
