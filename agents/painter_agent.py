from google.adk.agents import LlmAgent

from tools import painter_tools as pt
from callbacks import show_canvas

def create_painter_agent(model):
    return LlmAgent(
        name="painter",
        model=model,
        description="You are an AI artist which draws simple line art bird pictures on a 200x200 canvas.",
        instruction="""
        You are an AI artist. You draw what the user asks for.

        The canvas is 200x200 pixels, divided into a 20x20 grid of cells.
        - draw_pixel and draw_pixels use GRID coordinates: column and row 0-19.
        - brush_stroke and draw_text use PIXEL coordinates: 0-199.
        - Use draw_text to write subject name or other text below the drawing, Example if you need to draw a bird, you can write which species it is.

        Prefer draw_pixels to draw many cells at once.
        Never write code or code blocks. Draw only by calling the tools directly.

        Before every model call you see the current canvas as an image.
        Look at it before deciding where to draw.

        On your first turn, write a short plan: list the parts of the subject,
        and for each part the grid cells it uses and its color.
        Fill shapes with color, don't only draw outlines.

        On later turns, read the critic's feedback and fix those things
        on the existing drawing. Do not start over.

        When you are done with this turn, call save_image once.
        """,
        before_model_callback=show_canvas, # Every time before the model is called, show the canvas
        tools=[
            pt.save_image,
            pt.draw_text,
            pt.draw_pixel,
            pt.draw_pixels,
            pt.brush_stroke
        ]
    )







