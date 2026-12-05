\# Exercicio 4.2 - MCP server de tarefas



Servidor MCP que expoe duas tools (criar\_tarefa e listar\_tarefas) e as

implementa chamando a API REST do exercicio 4.1 em http://localhost:8000.



\## Como rodar



1\. Suba a API do 4.1: python -m uvicorn app.main:app --port 8000

2\. Neste repo: pip install -r requirements.txt

3\. Teste: python cliente\_teste.py



\## Reflexao



O MCP escondeu os detalhes HTTP da API (URL, porta, verbo e formato do JSON):

o agente so precisa chamar criar\_tarefa(titulo), sem saber que por tras existe

um POST /tarefas em localhost:8000.

