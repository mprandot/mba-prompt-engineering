# Pull, Otimização e Avaliação de Prompts com LangChain e LangSmith

## Ordem de execução


## VirtualEnv para Python

Crie e ative um ambiente virtual antes de instalar dependências:

```bash
python3 -m venv venv
source venv/bin/activate  # No Windows: venv\Scripts\activate
pip install -r requirements.txt
```



### Executar pull dos prompts ruins

```bash
python src/pull_prompts.py
```

### Fazer push dos prompts otimizados

```bash
python src/push_prompts.py
```


### Executar avaliação

```bash
python src/evaluate.py
```


### Como validar

```bash
pytest tests/test_prompts.py
```

## Repositórios úteis

- [Repositório boilerplate do desafio](https://github.com/devfullcycle/desafio-prompt-engineer/)
- [LangSmith Documentation](https://docs.smith.langchain.com/)
- [Prompt Engineering Guide](https://www.promptingguide.ai/)



## Técnicas utilizadas

### Chain of thought

Utilizando chain of thought para fazer com que o modelo repense a captura de informações, validando se deixou passar
algo ou se não está criando coisas aleatórias. Isso garante que vamos ter
uma extração de dados mais concisa e fiel aos relatos dos usuários.

### Few-shot 

Utilizando a técnica de few-shot para dar ao modelo exemplos de como deve ser a entrada e saída do prompt. Isso garante
uma resposta mais precisa e voltada para o formato que estamos esperando, melhorando a qualidade da user story gerada
pelo modelo e consequentemente reduzindo a quantidade de tokens gastos.

## Resultados finais

Dashboard do langsmith analisando custo x interações:

https://smith.langchain.com/o/ca40e01b-0c1d-45ae-bdb9-bf46f5e71dbd/dashboards/projects/d2e47dc4-f771-4178-bf27-a42df81f9b86

![img.png](img.png)

Link do prompt no langsmith hub:

https://smith.langchain.com/hub/prompt1-teste/bug_to_user_story_v2?organizationId=ca40e01b-0c1d-45ae-bdb9-bf46f5e71dbd

Utilização da guia de tracing para entender problemas no prompt e análise dos resultados.

![alt text](image.png)


2. **README.md deve conter:**

   A) **Seção "Técnicas Aplicadas (Fase 2)"**:

   - Quais técnicas avançadas você escolheu para refatorar os prompts
   - Justificativa de por que escolheu cada técnica
   - Exemplos práticos de como aplicou cada técnica

   B) **Seção "Resultados Finais"**:

   - Link público do seu dashboard do LangSmith mostrando as avaliações
   - Screenshots das avaliações com as notas mínimas de 0.9 atingidas
   - Tabela comparativa: prompts ruins (v1) vs prompts otimizados (v2)

   C) **Seção "Como Executar"**:

   - Instruções claras e detalhadas de como executar o projeto
   - Pré-requisitos e dependências
   - Comandos para cada fase do projeto

3. **Evidências no LangSmith**:
   - Link público (ou screenshots) do dashboard do LangSmith
   - Devem estar visíveis:

     - Dataset de avaliação com ≥ 20 exemplos
     - Execuções dos prompts v1 (ruins) com notas baixas
     - Execuções dos prompts v2 (otimizados) com notas ≥ 0.9
     - Tracing detalhado de pelo menos 3 exemplos

---

## Dicas Finais

- **Lembre-se da importância da especificidade, contexto e persona** ao refatorar prompts
- **Use Few-shot Learning com 2-3 exemplos claros** para melhorar drasticamente a performance
- **Chain of Thought (CoT)** é excelente para tarefas que exigem raciocínio complexo (como análise de PRs)
- **Use o Tracing do LangSmith** como sua principal ferramenta de debug - ele mostra exatamente o que o LLM está "pensando"
- **Não altere os datasets de avaliação** - apenas os prompts em `prompts/bug_to_user_story_v2.yml`
- **Itere, itere, itere** - é normal precisar de 3-5 iterações para atingir 0.9 em todas as métricas
- **Documente seu processo** - a jornada de otimização é tão importante quanto o resultado final
