from research_agent.core.config import settings
from research_agent.llm.client import LLM


class ReserachAgent:
    def __init__(self):
        self.max_iterations = settings.max_iterations
        self.max_tool_calls = settings.max_tool_calls

    def run(self, query):
        llm = LLM()
        response = llm.generate(query)
        return response.output_text


agent = ReserachAgent()
print(agent.run("What is the full form of SOS?"))
