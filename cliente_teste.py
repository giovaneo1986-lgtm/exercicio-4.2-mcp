# cliente_teste.py
# Sobe o servidor_mcp.py via stdio, chama as tools e imprime UM envelope JSON.
import asyncio
import json
import os
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

SERVIDOR = Path(__file__).with_name("servidor_mcp.py")


def ler_resultado(resultado, esperar_lista: bool):
    """Converte o retorno de call_tool em objeto Python.

    Dependendo da versao do SDK, o resultado vem em `structuredContent` ou como
    uma lista de blocos de texto em `content` (uma lista vira um bloco por item).
    """
    if resultado.isError:
        textos = [getattr(c, "text", "") for c in resultado.content]
        raise RuntimeError("a tool devolveu erro: " + " ".join(textos))

    estruturado = resultado.structuredContent
    if estruturado is not None:
        if isinstance(estruturado, dict) and set(estruturado) == {"result"}:
            return estruturado["result"]
        return estruturado

    itens = [json.loads(c.text) for c in resultado.content if getattr(c, "text", None)]
    if esperar_lista:
        if len(itens) == 1 and isinstance(itens[0], list):
            return itens[0]
        return itens
    return itens[0]


async def main() -> dict:
    params = StdioServerParameters(command=sys.executable, args=[str(SERVIDOR)])
    # Os logs do servidor vao para o "nada": o stdout deste script deve ter so o JSON.
    with open(os.devnull, "w") as silencio:
        async with stdio_client(params, errlog=silencio) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()

                tools = await session.list_tools()
                nomes = [t.name for t in tools.tools]

                criar = await session.call_tool("criar_tarefa", {"titulo": "tarefa via mcp"})
                listar = await session.call_tool("listar_tarefas", {})

                return {
                    "tools": nomes,
                    "criar_resultado": ler_resultado(criar, esperar_lista=False),
                    "listar_resultado": ler_resultado(listar, esperar_lista=True),
                }


if __name__ == "__main__":
    print(json.dumps(asyncio.run(main()), ensure_ascii=False))
