from crewai import Agent
writer = Agent(role='Writer', goal='Write report', backstory='Author')
