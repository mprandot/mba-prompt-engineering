"""
Script para fazer pull de prompts do LangSmith Prompt Hub.

Este script:
1. Conecta ao LangSmith usando credenciais do .env
2. Faz pull dos prompts do Hub
3. Salva localmente em prompts/bug_to_user_story_v1.yml

SIMPLIFICADO: Usa serialização nativa do LangChain para extrair prompts.
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv
from langchain import hub
from utils import save_yaml, check_env_vars, print_section_header
from langsmith import Client
from langchain_core.prompts import ChatPromptTemplate


load_dotenv()


def pull_prompts_from_langsmith():
    client = Client()

    prompt: ChatPromptTemplate = client.pull_prompt(
        "leonanluppi/bug_to_user_story_v1",
        include_model=True,
    )

    # Salvar o prompt conforme solicitado
    print_section_header("Salvando Prompt")
    save_yaml(prompt.dict(), "prompts/raw_prompts.yml")
    print("✅ Prompt salvo com sucesso em prompts/raw_prompts.yml")


def main():
    pull_prompts_from_langsmith()


if __name__ == "__main__":
    sys.exit(main())
