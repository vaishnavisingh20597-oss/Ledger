import logging
import time

from flask import Flask, jsonify, render_template, request

from ledger.database import get_kpis
from ledger.rag import answer_question

MAX_QUESTION_LENGTH = 500


def create_app(db_path, chunks, ask=answer_question, company="Apple"):
    app = Flask(__name__)
    @app.get("/")
    def dashboard():
        return render_template(
            "dashboard.html", company=company, kpis=get_kpis(db_path, company)
        )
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

        if not isinstance(question, str) or not question.strip():
            return jsonify({"error": "question is required"}), 400
        if len(question) > MAX_QUESTION_LENGTH:
            return jsonify({"error": "question is too long"}), 400

        start = time.time()
        answer = ask(question.strip(), get_kpis(db_path, company), chunks)
        app.logger.log(
            logging.WARNING if answer["source"] == "extractive" else logging.INFO,
            "source=%s seconds=%.1f", answer["source"], time.time() - start,
        )
        return jsonify(answer)

    return app