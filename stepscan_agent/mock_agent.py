from google.adk.agents import Agent
from google.adk.agents.invocation_context import InvocationContext
from google.adk.events import Event
from google.genai import types
from typing import AsyncGenerator

class MockLlmAgent(Agent):
    async def _run_async_impl(self, ctx: InvocationContext) -> AsyncGenerator[Event, None]:
        if self.name == "sensor_agent":
            response = "**Sensor Agent**: Pressure data collected. Max:87.3, Arch:31.2"
        elif self.name == "visualization_agent":
            response = "**Visualization Agent**: Heatmap generated."
        elif self.name == "diagnosis_agent":
            response = "**Diagnosis Agent**: No flat foot, mild right imbalance."
        elif self.name == "recommendation_agent":
            response = "**Recommendation Agent**: Exercises: Single-leg stance, calf raises."
        else:
            response = f"**{self.name}**: Processing."
        part = types.Part(text=response)
        content = types.Content(role="model", parts=[part])
        yield Event(author=self.name, content=content)
