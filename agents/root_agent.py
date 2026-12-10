# Root agent is the main agent that orchestrates the entire drawing process using 
from google.adk.agents import LoopAgent # getting old but works for now
from agents.painter_agent import create_painter_agent
from agents.critic_agent import create_critic_agent


def create_root_agent(model):
    painter_agent = create_painter_agent(model)
    critic_agent = create_critic_agent(model)

    return LoopAgent(
        name="Refinement_Loop",
        # Paint first, then critique
        sub_agents=[painter_agent, critic_agent],
        max_iterations=30 #safety limit, one iteration is round of drawing and critiquing
    )
