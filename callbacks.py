from tools.painter_tools import _get_canvas_png
from google.genai import types # types has ready made parts for the model messages to use

def show_canvas(callback_context, llm_request):
    """Adds the current canvas image to every request before it goes to the model."""
    # get curren canvas as PNG bytes
    png = _get_canvas_png()

    # make image part for the model
    image_part = types.Part.from_bytes(data=png, mime_type="image/png")

    # short text to tell the model what the image is
    text_part = types.Part.from_text(text="This is the current canvas.")

    # add both parts as a new content to the request
    llm_request.contents.append(
        types.Content(role="user", parts=[text_part, image_part])
    )

    # None = let the request continue to the model normally
    return None