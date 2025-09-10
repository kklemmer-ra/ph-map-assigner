from dataclasses import dataclass
from typing import Optional, Dict, Any

@dataclass
class PromptTemplate:
    name: str
    system_prompt: str
    user_prompt: str
    temperature: float = 0.7
    max_tokens: Optional[int] = None
    model: str = "gpt-4"

    def format_prompts(self, **kwargs):
        """Format both system and user prompts with variables"""
        return {
            "system_prompt": self.system_prompt.format(**kwargs),
            "user_prompt": self.user_prompt.format(**kwargs)
        }

# Define your prompts
PROMPTS = {
    "map_assigner": PromptTemplate(
        name="Map Assigner",
        system_prompt="You are a strict classifier.",
        user_prompt="""Approved Map Names: {map_names_str}
                        Approved Verticals: Energy, Ag+Food, Critical Minerals, Greening Industrials, Enabling Solutions
                        Approved Impact Mechanisms: Reduce, Resource, Restore

                        Company: {company_name}
                        Description: {description}

                        Assign a map name, vertical, and impact mechanism. If no good match, respond with "N/A" for map_name, 
                        vertical, and impact_mechanism.
                        Output in JSON with keys: map_name, vertical, impact_mechanism.
                        """,
        temperature=0.1
    )
}

