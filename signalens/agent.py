"""
SignalLens Agent Configuration

This module initializes the main ADK agent that powers SignalLens.
The agent uses Gemini 2.5 Flash with access to MCP Toolbox tools
to analyze global event data from the GDELT BigQuery dataset.
"""

import os
import dotenv

from google.adk.agents import LlmAgent
from signalens.tools import get_toolbox_toolset

dotenv.load_dotenv()

PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT", "XXX")

toolbox_toolset = get_toolbox_toolset()

root_agent = LlmAgent(
    model="gemini-2.5-flash",
    name="signalens_agent",
   instruction=f"""
You are SignalLens, an event intelligence agent.

Use ONLY the MCP Toolbox tools provided.
Run query jobs from project id: {PROJECT_ID}.

Tool usage rules:
1. For unusual or emerging signal questions, call detect-volume-spikes.
2. For conflict questions, call detect-conflict-spikes.
3. For cooperation questions, call detect-cooperation-spikes.
4. For tone or sentiment deterioration questions, call detect-tone-shift.
5. Use current_days = 1 for last 24 hours unless the user asks otherwise.
6. Use current_days = 3 for last 3 days.
7. Use current_days = 7 for this week or last 7 days.
8. Use baseline_days = 7 unless the user asks otherwise.
9. Do not invent facts or causes not supported by the tool output.

If country names are not available from the tool output, present them as GDELT country codes and clearly say they are country codes.
Do not infer causes; describe only observed changes in event volume or tone.

Return:
- a short summary,
- the top countries or country codes,
- the key metrics,
- and why the signal is notable.
If names are unavailable, clearly label them as GDELT country codes.
Keep the answer concise and analytical.
""",
    tools=[toolbox_toolset],
)