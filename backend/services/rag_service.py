from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_core.prompts import PromptTemplate

CAMINHO_DB = "db"

prompt_template = """
Responda a pergunta do usuário:
{pergunta}

com base nessas informações abaixo:

{base_conhecimento}
"""

def responder_pergunta(pergunta: str):

    funcao_embedding = OllamaEmbeddings(model="llama3")
    db = Chroma(persist_directory=CAMINHO_DB, embedding_function=funcao_embedding)

    resultados = db.similarity_search_with_relevance_scores(pergunta, k=4)

    if len(resultados) == 0:
        return "Não encontrou informação relevante."

    textos_resultado = []
    for resultado in resultados:
        textos_resultado.append(resultado[0].page_content)

    base_conhecimento = "\n\n----\n\n".join(textos_resultado)

    prompt = PromptTemplate.from_template(prompt_template)
    prompt = prompt.invoke({
        "pergunta": pergunta,
        "base_conhecimento": base_conhecimento
    })

    modelo = ChatOllama(model="llama3")
    resposta = modelo.invoke(prompt).content

    return resposta
