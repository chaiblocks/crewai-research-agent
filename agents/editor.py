from crewai import Agent
editor = Agent(role='Editor', goal='Review report', backstory='Critic')
