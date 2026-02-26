"""
Script para fazer push de prompts otimizados ao LangSmith Prompt Hub.

Este script:
1. Lê os prompts otimizados de prompts/bug_to_user_story_v2.yml
2. Valida os prompts
3. Faz push PÚBLICO para o LangSmith Hub
4. Adiciona metadados (tags, descrição, técnicas utilizadas)

SIMPLIFICADO: Código mais limpo e direto ao ponto.
"""

import os
import sys
from dotenv import load_dotenv
from langchain import hub
from langchain_core.prompts import ChatPromptTemplate
from utils import load_yaml, check_env_vars, print_section_header
from langsmith import Client
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()


def push_prompt_to_langsmith(prompt_name: str, prompt_data: dict) -> bool:
    client = Client()

    promptContent = load_yaml("prompts/bug_to_user_story_v2.yml")

    prompt = ChatPromptTemplate.from_messages([
        ("system", promptContent["bug_to_user_story_v2"]["system_prompt"]),
        ("human",  promptContent["bug_to_user_story_v2"]["user_prompt"]),
    ])
    
    result = client.push_prompt(
        "bug_to_user_story_v2",
        object=prompt,
        is_public=True,
        description=promptContent["bug_to_user_story_v2"].get("description"),
        tags=promptContent["bug_to_user_story_v2"].get("tags"),
    )
    
    print(result)


def validate_prompt(prompt_data: dict) -> tuple[bool, list]:
    errors = []

    required_fields = ["description", "system_prompt", "user_prompt", "version", "created_at", "tags"]
    for field in required_fields:
        if field not in prompt_data:
            errors.append("Campo obrigatório ausente: '{field}'")

    is_valid = len(errors) == 0
    return (is_valid, errors)


def main():
    
    prompt_file = "prompts/bug_to_user_story_v2.yml"

    raw = load_yaml(prompt_file)

    if raw is None:
        print("Não foi possível carregar '{prompt_file}'")
        return 1

    
    prompt_name = list(raw.keys())[0]
    
    prompt_data = raw[prompt_name]
    print("Prompt carregado com sucesso")

    
    is_valid, errors = validate_prompt(prompt_data)

    if not is_valid:
        print("Prompt inválido\n")
        return 1


    push_prompt_to_langsmith(prompt_name, prompt_data)

if __name__ == "__main__":
    sys.exit(main())
