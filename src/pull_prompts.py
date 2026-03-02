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
from dotenv import load_dotenv
from utils import save_yaml
from langsmith import Client
from langchain_core.prompts import ChatPromptTemplate


load_dotenv()


def pull_prompts_from_langsmith():
    client = Client()

    prompt: ChatPromptTemplate = client.pull_prompt(
        "leonanluppi/bug_to_user_story_v1",
        include_model=True,
    )

    save_yaml(prompt.to_json(), "prompts/raw_prompts.yml")

    print("Prompt salvo")


def main():
    pull_prompts_from_langsmith()


if __name__ == "__main__":
    sys.exit(main())
