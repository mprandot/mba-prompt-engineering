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