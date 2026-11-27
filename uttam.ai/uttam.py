from datetime import datetime
import webbrowser

from abc import ABC, abstractmethod
class Skill(ABC):
    @property
    @abstractmethod
    def name(self) -> str:
        pass
    @abstractmethod
    def can_handle(self, command : str) -> bool:
        pass
    @abstractmethod
    def execute(self, command: str) -> str:
        pass

class GreetSkill(Skill):
    @property
    def name(self):
        return "Greet"
    def can_handle(self, command: str) -> bool:
        return "hi" in command.lower() or "hello" in command.lower() 

    def execute(self, command):
        return "Hello! How can I help you?"

class TimeSkill(Skill):
    @property
    def name(self):
        return "Time"
    def can_handle(self, command: str) -> bool:
        return "time" in command.lower()
    def execute(self, command: str) -> str:
        now = datetime.now()
        return f"Current time is {now.strftime('%H:%M:%S')}"

class OpenBrowserAppsSkill(Skill):
    @property
    def name(self):
        return "Open In Browser"
    def can_handle(self, command):
        return "youtube" in command.lower() or "browser" in command.lower() or "spotify" in command.lower()
    def execute(self, command):
        sites = {
            "youtube": "https://youtube.com",
            "spotify": "https://spotify.com",
            "browser": "https://www.google.com/"
            }
        if "youtube" in command.lower():
            webbrowser.open(sites["youtube"]) 
        elif "spotify" in command.lower():
            webbrowser.open(sites["spotify"]) 
        else:
            webbrowser.open(sites["browser"]) 

        return f"executing command: {command}"

class Assistant:
    def __init__(self, name : str) -> None:
        self.name = name
        self.skills = []

    def register_skills(self, skill : Skill)-> None:
        self.skills.append(skill)

    def process(self, command: str) -> str:
        for skill in self.skills:
            if skill.can_handle(command):   
                return skill.execute(command) 
        return "I don't understand that command" 

    def __str__(self) -> str:
        skill_names = ", ".join(skill.name for skill in self.skills)
        return f"Assistant: {self.name} | Skills: {skill_names}"
            

uttam = Assistant("UTTAM")
uttam.register_skills(GreetSkill())
uttam.register_skills(TimeSkill())
uttam.register_skills(OpenBrowserAppsSkill())
print(uttam)
print(f"UTTAM: {uttam.process('hello UTTAM')}")
print(f"UTTAM: {uttam.process('what is the time?')}")
print(f"UTTAM: {uttam.process('open spotify')}")