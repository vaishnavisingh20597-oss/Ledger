from ledger.rag import answer_question

KPIS = [("revenue", 2024, 391035.0)]
CHUNKS = ["Suppliers are located outside the U.S."]


def fake_search(question, chunks):
    return [(chunk, 0.9) for chunk in chunks]


def fake_llm(prompt):
    assert "Suppliers are located outside the U.S." in prompt
    assert "supplier risks" in prompt
    return "Fake answer"


def broken_llm(prompt):
    raise OSError("Ollama is not running")


def test_kpi_question_uses_database():
    result = answer_question("What was revenue in 2024?", KPIS, CHUNKS, fake_search, broken_llm)
    assert result["source"] == "database"
    assert "391,035" in result["answer"]


def test_open_question_uses_llm_with_passages():
    result = answer_question("supplier risks", KPIS, CHUNKS, fake_search, fake_llm)
    assert result["source"] == "llm"
    assert result["answer"] == "Fake answer"
    assert result["passages"] == CHUNKS


def test_falls_back_to_passage_if_llm_fails():
    result = answer_question("supplier risks", KPIS, CHUNKS, fake_search, broken_llm)
    assert result["source"] == "extractive"
    assert result["answer"] == CHUNKS[0]


def test_no_text_found():
    result = answer_question("supplier risks", KPIS, [], fake_search, broken_llm)
    assert result["source"] == "none"