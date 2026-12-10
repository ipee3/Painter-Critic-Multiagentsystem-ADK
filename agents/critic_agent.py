from google.adk.agents import LlmAgent
from google.adk.tools import exit_loop
from callbacks import show_canvas

def create_critic_agent(model):
    return LlmAgent(
        name="Critic",
        model=model,
        description="You are a critic of the painter's work.",
        instruction="""
            You are an art critic. You evaluate the Painter's drawing of the
            subject the user asked for.

            Before every model call you see the current canvas as an image.
            Base your feedback ONLY on what you see in the image.

            The canvas is 200x200 pixels, divided into a 20x20 grid of cells.
            Give positions as grid coordinates (column, row), both 0-19.

            Every turn:
            1. Briefly describe what you see on the canvas.
            2. Give the drawing a score from 1 to 10, judging shape, proportions,
            colors and detail. Be strict: a blocky or plain drawing is at most 6.
            3. Only if the score is 8 or higher, call the exit_loop tool.
            4. Otherwise give at most 3 concrete fixes, each with grid coordinates,
            e.g. "The beak is missing, add 2 orange cells right of the head at (14, 6)."
        """,
        before_model_callback=show_canvas, # Every time before the model is called, show the canvas
        tools=[
            exit_loop
        ]
    )