from crewai import Crew, Process
from agents.researcher import researcher
from agents.writer import writer
from tasks.research import research_task
from tasks.writing import writing_task

crew = Crew(
    agents=[researcher, writer],
    tasks=[research_task, writing_task],
    process=Process.sequential
)
result = crew.kickoff()
print(result)

# Task output fix
