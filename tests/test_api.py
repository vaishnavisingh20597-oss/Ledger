from ledger.api import create_app
from ledger.database import save_kpis


def fake_ask(question, kpis, chunks):
    return {"answer": "Fake answer", "source": "llm", "passages": chunks}


def make_client(tmp_path):
    db = tmp_path / "test.db"
    row = {"label": "Total net sales", "year": 2024, "value": 391035.0}
    save_kpis(db, "Apple", [row])
    app = create_app(db, ["Some passage"], ask=fake_ask)
    return app.test_client()


def test_health(tmp_path):
    response = make_client(tmp_path).get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_kpis_are_returned(tmp_path):
    response = make_client(tmp_path).get("/api/kpis")
    assert response.get_json() == [
        {"kpi": "revenue", "year": 2024, "value": 391035.0}
    ]


def test_ask_returns_answer(tmp_path):
    response = make_client(tmp_path).post("/api/ask", json={"question": "risks?"})
    assert response.status_code == 200
    assert response.get_json()["answer"] == "Fake answer"


def test_bad_questions_are_rejected(tmp_path):
    client = make_client(tmp_path)
    for body in [{}, {"question": "  "}, {"question": 5}, {"question": "a" * 501}, []]:
        assert client.post("/api/ask", json=body).status_code == 400
def test_dashboard_page_is_served(tmp_path):
    response = make_client(tmp_path).get("/")
    page = response.get_data(as_text=True)

    assert response.status_code == 200
    assert "Ledger" in page
    assert 'id="kpi-table"' in page
    assert 'id="question"' in page
def test_form_question_shows_answer_and_source(tmp_path):
    client = make_client(tmp_path)
    response = client.post("/", data={"question": "risks?"})
    page = response.get_data(as_text=True)

    assert response.status_code == 200
    assert "Fake answer" in page
    assert "Source: llm" in page
    assert "Some passage" in page


def test_blank_form_question_shows_error(tmp_path):
    response = make_client(tmp_path).post("/", data={"question": "   "})
    assert response.status_code == 400
    assert "question is required" in response.get_data(as_text=True)