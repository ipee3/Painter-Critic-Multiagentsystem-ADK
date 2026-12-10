from io import BytesIO
import os
from PIL import Image, ImageDraw, ImageFont
from google.adk.tools import ToolContext

os.makedirs("history_images", exist_ok=True)
os.makedirs("final_images", exist_ok=True)
image = Image.new("RGB", (200, 200), "white") # makes one white canvas to memory and image is the object that holds the canvas
draw = ImageDraw.Draw(image) # draw makes pen which draws directly on the image object

GRID = 20 # grid has 20 x 20 pixels
CELL = image.width // GRID # number of cells in the image, if Grid is 20, then CELL is 10 (10x10 cells)

# _get_canvas_png reads image object where is everything drawn so far
def _get_canvas_png() -> bytes: 
    """Returns the canvas as a PNG image."""
    buffer = BytesIO() # Create a "empty file" to store the image
    image.save(buffer, format="PNG") # Save the image to the buffer
    return buffer.getvalue() #Retun the image as a bytes object

# Draws a single pixel on the canvas, col and row are the coordinates of the pixel
def draw_pixel(column: int, row: int, color: str = "black") -> str:
    """Fills one cell of the 20x20 grid. column and row are 0-19, (0, 0) is top-left.
    color: a color name like "red", "brown", "orange" or a hex code like "#8B4513"."""
    x = column * CELL
    y = row * CELL
    draw.rectangle((x, y, x + CELL - 1, y + CELL - 1), fill=color)
    return "ok"

def draw_pixels(cells: list[list[int]], color: str = "black") -> str:
    """Fills many grid cells at once. cells is a list of [column, row] pairs, each 0-19.
    color: a color name like "red", "brown", "orange" or a hex code like "#8B4513"."""
    for column, row in cells:
        draw_pixel(column, row, color)
    return "ok"

def brush_stroke(points: list[list[int]], color: str = "black", width: int = 3) -> str:
    """Draws a smooth freehand stroke through a list of [x, y] pixel points (0-199).
    color: a color name like "red", "brown", "orange" or a hex code like "#8B4513"."""
    if len(points) < 2:
        return "error: need at least 2 points"
    draw.line([tuple(p) for p in points], fill=color, width=width, joint="curve")
    r = width // 2
    for x, y in points:  # pyöristetyt kulmat ja päät
        draw.ellipse((x - r, y - r, x + r, y + r), fill=color)
    return "ok"

def draw_text(text: str, x: int, y: int) -> str:
     """Draws black text on the canvas."""
     draw.text((x, y), text, font=ImageFont.load_default(), fill="black")
     return "ok"

round_number = 0
run_folder = None  # no folder yet, the first save creates it
def save_image(tool_context: ToolContext) -> str:
    """Saves the canvas and ends your turn. Call this ONCE, when you are done drawing this round."""
    global round_number, run_folder

    # First save of this run: find the first free run_N folder and create it
    if run_folder is None:
        n = 1
        while os.path.exists(f"history_images/run_{n}"):
            n += 1
        run_folder = f"history_images/run_{n}"
        os.makedirs(run_folder)

    round_number += 1
    path = f"{run_folder}/image_round_{round_number}.png"
    image.save(path)
    tool_context.actions.skip_summarization = True  # ends the painter's turn
    return f"Image saved to {path}"

def _save_final_image():
    """Saves the final image to th final_images folder """
    number = 1
    path = f"final_images/image_final_{number}_run.png"
    while os.path.exists(path):
        number += 1
        path = f"final_images/image_final_{number}_run.png"
    image.save(path)
    return f"Final image saved as image_final_{number}_run.png to final_images folder"

# def draw_line(x1: int, y1: int, x2: int, y2: int) -> str:
#     """Draws a black line on the canvas."""
#     draw.line((x1, y1, x2, y2), fill="black", width=2)
#     return "ok"


# def draw_rectangle(x1: int, y1: int, x2: int, y2: int, filled: bool = False) -> str:
#     """Draws a rectangle. If filled is false, only the outline is drawn."""
#     draw.rectangle((x1, y1, x2, y2), fill="black" if filled else None, outline="black", width=2)
#     return "ok"


# def draw_ellipse(x1: int, y1: int, x2: int, y2: int, filled: bool = False) -> str:
#     """Draws an ellipse. If filled is false, only the outline is drawn."""
#     draw.ellipse((x1, y1, x2, y2), fill="black" if filled else None, outline="black", width=2)
#     return "ok"
