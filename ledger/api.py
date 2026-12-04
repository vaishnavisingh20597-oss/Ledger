import logging
import time

from flask import Flask, jsonify, render_template, request

from ledger.database import get_kpis
from ledger.rag import answer_question

MAX_QUESTION_LENGTH = 500


def check_question(question):
    """Return an error message, or None if the question is fine."""
    if not isinstance(question, str) or not question.strip():
        return "question is required"
    if len(question) > MAX_QUESTION_LENGTH:
        return "question is too long"
    return None


def create_app(db_path, chunks, ask=answer_question, company="Apple"):
    app = Flask(__name__)

    def run_question(question):
        start = time.time()
        answer = ask(question.strip(), get_kpis(db_path, company), chunks)
        app.logger.log(
            logging.WARNING if answer["source"] == "extractive" else logging.INFO,
            "source=%s seconds=%.1f", answer["source"], time.time() - start,
        )
        return answer

    def show_page(**extra):
        kpis = get_kpis(db_path, company)
        return render_template("dashboard.html", company=company, kpis=kpis, **extra)

    @app.get("/")
    def dashboard():
        return show_page()

    @app.post("/")
    def ask_form():
        question = request.form.get("question")
        error = check_question(question)
        if error:
            return show_page(error=error), 400
        return show_page(question=question, result=run_question(question))

    @app.get("/health")
    def health():
        return jsonify({"status": "ok"})

    @app.get("/api/kpis")
    def kpis():
        rows = get_kpis(db_path, company)
        return jsonify([{"kpi": k, "year": y, "value": v} for k, y, v in rows])

    @app.post("/api/ask")
    def ask_route():
        data = request.get_json(silent=True)
        question = data.get("question") if isinstance(data, dict) else None
        error = check_question(question)
        if error:
            return jsonify({"error": error}), 400
        return jsonify(run_question(question))

    return app