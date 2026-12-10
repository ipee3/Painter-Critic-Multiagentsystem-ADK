# Painter–Critic Multi Agent System

## Overview

Painter–Critic Multi-Agent System is the implementation of the third weekly assignment of the University of Oulu's AI Engineering course (2026). The system consists of two AI agents that work together iteratively to create a digital drawing.

The system consists of two agents:

- **Painter agent** is responsible for creating and modifying the digital drawing.
- **Critic agent** visually evaluates the resulting drawing and provides concrete suggestions for improvements to the Painter agent.

The agents take turns working on the drawing. The Painter agent makes changes to the drawing, after which the Critic agent reviews the result and provides feedback for the next iteration. The process continues until the Critic agent gives the drawing a score of at least 8/10 and calls ADK's `exit_loop` tool. The maximum number of iterations is set to 30. One iteration consists of one working cycle between the Painter and Critic agents.

Both agents receive visual information about the current drawing by calling the `show_canvas` callback function. It retrieves the latest image from the canvas and passes it to the language model as part of a multimodal request. This allows both agents to base their actions directly on the current visual result.

## Drawing subject

The subject of the drawing is a bird. The Painter agent's task is to create a recognisable digital drawing of a bird and improve it based on the feedback provided by the Critic agent.

## Architecture and design decisions

Google ADK's `LoopAgent` was chosen to manage the collaboration between the agents and the iterations.

`LoopAgent` is suitable for this purpose because it allows the Painter and Critic agents to work in turns without having to manage the iterations using custom Python loops. It also handles the maximum number of iterations. The Critic agent can stop the process before reaching the maximum number of iterations by calling ADK's built-in `exit_loop` tool.

This approach keeps the collaboration between the agents clear and manageable.

## Drawing tools

The Painter agent has the following drawing and editing tools available:

- **Image saving:** saving the drawing as an image file.
- **Text drawing:** writing text on the canvas.
- **Single pixel drawing:** drawing a single pixel.
- **Multiple pixel drawing:** drawing multiple pixels with a single tool call.
- **Freehand drawing:** drawing freehand lines and shapes.

Python's Pillow library was chosen for image processing. The tools were designed to be simple and clearly defined so that the Painter agent can manage the drawing process through different tool calls. In particular, drawing multiple pixels at once makes the process more efficient than drawing individual pixels.

## Running the project

### Requirements

Running the project requires a Python environment and a connection to the University of Oulu's Lehmus AI service. Make sure you are connected to the university network, for example, using a VPN.

Install the dependencies in the project's root directory:

```bash
pip install -r requirements.txt
```

### Environment variables

Create a `.env` file in the project's root directory and add the credentials and settings required for the Lehmus AI service:

```env
Lehmus_Model_ID=your_model_id
Lehmus_API_KEY=your_api_key
Lehmus_base_url=your_base_url
```

Replace the values with your own Lehmus AI settings.

### Execution

Run the system from the project's root directory:

```bash
python main.py
```

## Output files and conversation history

The project includes the results of nine runs.

- **`history_images/`** contains the images saved during each run (`run_1`, `run_2`, ... `run_9`). The folders contain the drawing at different stages, making it possible to follow its progress step by step.
- **`final_images/`** contains the final image from each run.
- **Conversation log** contains the conversation history between the agents from all runs. It can be used to review the Painter agent's decisions and the Critic agent's feedback, as well as how they affected the development of the drawing.

## Observations on the painter's output images

The Painter agent was able to produce drawings that resemble birds, so the system achieved the main goal of the assignment. The iterative collaboration between the agents made it possible to improve the drawing based on feedback.

One possible improvement would be to allow the Painter agent to edit smaller areas of the drawing more precisely. For example, focusing on areas smaller than the current 20x20 pixel grid could help improve the level of detail and accuracy in the drawings.

Another possible direction for further development would be to use different language models for the Painter and Critic agents, so that the same language model would not be evaluating its own work. This would make it possible to investigate whether using different models improves the quality of the drawings. Additionally, the Critic agent could be replaced with a group of multiple agents, where critics using different language models evaluate the drawing independently. This would make it possible to investigate whether using multiple perspectives improves the quality and level of detail in the drawings.
