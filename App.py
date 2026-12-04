import gradio as gr
def greet(name, intensity):
    return f"Hello, {name}!!" * int(intensity)
demo = gr.Interface(fn=greet, inputs=["text", gr.Slider(1, 5, step=1)], outputs=["text"], title="Greeter", description="Enter your name and pick a repeat count. \n", live=True)
demo.launch()