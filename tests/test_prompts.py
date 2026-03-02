"""
Testes automatizados para validação de prompts.
"""
import pytest
import yaml
import sys
from pathlib import Path


# Adicionar src ao path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from utils import validate_prompt_structure

def load_prompts(file_path: str):
    """Carrega prompts do arquivo YAML."""
    with open(file_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)

class TestPrompts:
    def test_prompt_has_system_prompt(self):
        """Verifica se o campo 'system_prompt' existe e não está vazio."""
        all_prompts_content = load_prompts("prompts/bug_to_user_story_v2.yml")
        prompt_content = next(iter(all_prompts_content.values()))
        assert "system_prompt" in prompt_content, "O prompt deve ter um campo 'system_prompt'."
        assert prompt_content["system_prompt"].strip() != "", "O 'system_prompt' não pode estar vazio."

    def test_prompt_has_role_definition(self):
        """Verifica se o prompt define uma persona (ex: "Você é um Product Manager")."""
        all_prompts_content = load_prompts("prompts/bug_to_user_story_v2.yml")
        prompt_content = next(iter(all_prompts_content.values()))["system_prompt"]
        assert "Você é um Product Manager" in prompt_content

    def test_prompt_mentions_format(self):
        """Verifica se o prompt exige formato Markdown ou User Story padrão."""
        all_prompts_content = load_prompts("prompts/bug_to_user_story_v2.yml")
        prompt_content = next(iter(all_prompts_content.values()))["system_prompt"]
        assert "Sua missão é transformar relatos de bugs em User Stories completas e precisas, prontas para desenvolvimento." in prompt_content
        assert "7. A resposta SEMPRE deve estar em um formato de user stories." in prompt_content

    def test_prompt_has_few_shot_examples(self):
        """Verifica se o prompt contém exemplos de entrada/saída (técnica Few-shot)."""
        all_prompts_content = load_prompts("prompts/bug_to_user_story_v2.yml")
        prompt_content = next(iter(all_prompts_content.values()))["system_prompt"]
        assert "### Exemplo 1 — Simples (UI/Validação)" in prompt_content
        assert "### Exemplo 2 — Médio (Lógica de negócio com dados técnicos)" in prompt_content

    def test_prompt_no_todos(self):
        """Garante que você não esqueceu nenhum `[TODO]` no texto."""
        all_prompts_content = load_prompts("prompts/bug_to_user_story_v2.yml")
        prompt_content = next(iter(all_prompts_content.values()))["system_prompt"]
        assert not "[TODO]" in prompt_content

    def test_minimum_techniques(self):
        """Verifica (através dos metadados do yaml) se pelo menos 2 técnicas foram listadas."""
        all_prompts_content = load_prompts("prompts/bug_to_user_story_v2.yml")
        tags = next(iter(all_prompts_content.values()))["tags"]
        assert "chain-of-thought" in tags
        assert "few-shot" in tags

if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])