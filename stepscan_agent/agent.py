from google.adk.agents import SequentialAgent
from google.adk.tools import FunctionTool
from google.adk.sessions import InMemorySessionService
from google.adk.runners import Runner
from google.adk.artifacts import InMemoryArtifactService
from google.genai import types
from mock_agent import MockLlmAgent
from tools.pressure_tools import generate_foot_pressure_data, generate_heatmap_image, detect_foot_imbalance, get_exercise_recommendations
from tools.mcp_tools import add_to_calendar, create_task, save_to_notes

sensor_agent = MockLlmAgent(name="sensor_agent", tools=[FunctionTool(generate_foot_pressure_data)])
visualization_agent = MockLlmAgent(name="visualization_agent", tools=[FunctionTool(generate_heatmap_image)])
diagnosis_agent = MockLlmAgent(name="diagnosis_agent", tools=[FunctionTool(detect_foot_imbalance)])
recommendation_agent = MockLlmAgent(name="recommendation_agent", tools=[FunctionTool(get_exercise_recommendations), FunctionTool(add_to_calendar), FunctionTool(create_task), FunctionTool(save_to_notes)])

root_agent = SequentialAgent(name="stepscan_root_agent", sub_agents=[sensor_agent, visualization_agent, diagnosis_agent, recommendation_agent])

session_service = InMemorySessionService()
artifact_service = InMemoryArtifactService()
runner = Runner(agent=root_agent, app_name="stepscan_app", session_service=session_service, artifact_service=artifact_service)

async def process_query(user_id: str, session_id: str, user_message: str) -> str:
    session = await session_service.create_session(app_name="stepscan_app", user_id=user_id, session_id=session_id)
    content = types.Content(role="user", parts=[types.Part(text=user_message)])
    final_response = []
    async for event in runner.run_async(user_id=user_id, session_id=session_id, new_message=content):
        if event.content and event.content.parts:
            for part in event.content.parts:
                if hasattr(part, 'text') and part.text:
                    final_response.append(part.text)
    return "\n".join(final_response)
