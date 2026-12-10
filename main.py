import asyncio
import os
from dotenv import load_dotenv

from google.adk.models.lite_llm import LiteLlm
from agents.root_agent import create_root_agent
import tools.painter_tools as pt
from google.adk.runners import InMemoryRunner
from google.genai import types  

load_dotenv()

def init_model():
    return LiteLlm(
        model="openai/" + os.getenv("Lehmus_Model_ID"),
        api_base=os.getenv("Lehmus_base_url"),
        api_key=os.getenv("Lehmus_API_KEY"),
    )

async def main():
    model = init_model()
    root_agent = create_root_agent(model)

    runner = InMemoryRunner(agent=root_agent, app_name="painter_app")
    session = await runner.session_service.create_session(
        app_name="painter_app", user_id="iiro"
    )
    message = types.Content(role="user", parts=[types.Part.from_text(text="Draw a king bird sitting on a tree branch")])

    async for event in runner.run_async(
        user_id="iiro", session_id=session.id, new_message=message
    ):
        if not event.content or not event.content.parts:
            print(f"[{event.author}] (empty)", flush=True)
            continue
        for part in event.content.parts:
            if part.text:
                print(f"[{event.author}] {part.text}", flush=True)
            elif part.function_call:
                print(f"[{event.author}] called {part.function_call.name} {part.function_call.args}", flush=True)

    print("System:",pt._save_final_image())
    
if __name__ == "__main__":
    asyncio.run(main())