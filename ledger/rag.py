import json
import urllib.request

from ledger.answer import kpi_answer
from ledger.search import search

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2:3b"


def build_prompt(question, passages):
    context = "\n\n".join(passages)
    return (
        "Answer the question using only the context below. "
        "If the answer is not there, say you do not know.\n\n"
        f"Context:\n{context}\n\n"
        f"Question: {question}\nAnswer:"
    )


def ollama_generate(prompt):
    """Send a prompt to the local Ollama REST API."""
    body = json.dumps({
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": 0},
    }).encode("utf-8")
    request = urllib.request.Request(
        OLLAMA_URL, data=body, headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(request, timeout=180) as response:
        return json.loads(response.read())["response"].strip()


def result(answer, source, passages):
    return {"answer": answer, "source": source, "passages": passages}


def answer_question(question, kpis, chunks, search_fn=search, llm=ollama_generate):
    """Try the database first, then the LLM, then the best passage."""
    exact = kpi_answer(question, kpis)
    if exact:
        return result(exact, "database", [])

    passages = [chunk for chunk, _ in search_fn(question, chunks)]
    if not passages:
        return result("No relevant text found.", "none", [])

    try:
        answer = llm(build_prompt(question, passages))
    except (OSError, ValueError, KeyError):
        return result(passages[0], "extractive", passages)
    return result(answer, "llm", passages)