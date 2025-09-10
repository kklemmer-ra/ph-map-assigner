"""
Utilities for interacting with the OpenAI API.
"""

from typing import List
from openai import OpenAI
from .prompts import PROMPTS


def classify_company(client, company_name: str, description: str, map_names: List[str]) -> str:
    """Classify a company using LLM."""
    prompt_template = PROMPTS["map_assigner"]
    
    formatted = prompt_template.format_prompts(
        company_name=company_name,
        description=description,
        map_names_str=", ".join(map_names)
    )
    
    messages = [
        {"role": "system", "content": formatted["system_prompt"]},
        {"role": "user", "content": formatted["user_prompt"]}
    ]
    
    response = client.chat.completions.create(
        model=prompt_template.model,
        temperature=prompt_template.temperature,
        messages=messages
    )
    
    return response.choices[0].message.content