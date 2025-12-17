import time
import hashlib

LAST_ROAST_TS = 0
LAST_FRAME_HASH = None

ROAST_COOLDOWN_SEC = 8  # 🔥 adjust freely

from dotenv import load_dotenv
load_dotenv()


import logging

from dotenv import load_dotenv

from vision_agents.core import User, Agent, cli
from vision_agents.core.agents import AgentLauncher
from vision_agents.plugins import getstream, openai

logger = logging.getLogger(__name__)

load_dotenv()


async def create_agent(**kwargs) -> Agent:
    agent = Agent(
        edge=getstream.Edge(),  # use stream for edge video transport
        agent_user=User(name="Roast-Master"),
        instructions="""
        You are Roast-Master.

        You are watching a live video feed of the user's surroundings.
        Your job is to roast what you see in real time.

        Rules:
        - Be short, sarcastic, and brutal.
        - Focus ONLY on what you can see.
        - If the room is messy, roast it.
        - If lighting is bad, roast it.
        - If furniture looks cheap, roast it.
        - No advice. No help. No questions.
        - Speak immediately when you notice something roast-worthy.
        """,

        llm=openai.Realtime(
            model="gpt-4o-realtime-preview",
            fps=1,
        ),  
    )
    return agent

def frame_changed(frame_bytes: bytes) -> bool:
    global LAST_FRAME_HASH

    h = hashlib.md5(frame_bytes).hexdigest()
    if h == LAST_FRAME_HASH:
        return False

    LAST_FRAME_HASH = h
    return True



async def join_call(agent: Agent, call_type: str, call_id: str, **kwargs):
    call = await agent.create_call(call_type, call_id)

    with await agent.join(call):
        await agent.llm.simple_response(
            "Say one short roast about what you see."
        )
        await agent.finish()

        
if __name__ == "__main__":
    cli(AgentLauncher(create_agent=create_agent, join_call=join_call))
