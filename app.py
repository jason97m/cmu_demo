from flask import Flask, render_template, request
from web3 import Web3
import hashlib
import os

app = Flask(__name__)

# Assume these are already loaded from your existing deploy script
from scripts.deploy_contracts import load_contracts

w3, cmu_token, academic_registry, sbt_contract = load_contracts()


@app.route("/")
def index():
    return render_template("base.html")


# ---------------- FACULTY UI ----------------

@app.route("/faculty")
def faculty():
    return render_template("faculty_submit.html")


@app.route("/faculty/submit", methods=["POST"])
def faculty_submit():
    course = request.form["course"]
    content = request.form["content"]

    # Hash content
    content_hash = hashlib.sha256(content.encode()).hexdigest()

    tx = academic_registry.functions.storeContentHash(
        course,
        content_hash
    ).transact({"from": w3.eth.accounts[0]})

    return render_template(
        "faculty_submit.html",
        tx_hash=tx.hex()
    )


# ---------------- STUDENT PORTAL ----------------

@app.route("/student")
def student():
    return render_template("student_portal.html")


@app.route("/student/grade", methods=["POST"])
def view_grade():
    student = request.form["student"]
    course = request.form["course"]

    grade = academic_registry.functions.getGrade(student, course).call()

    return render_template(
        "student_portal.html",
        grade=grade
    )


@app.route("/student/quiz", methods=["POST"])
def submit_quiz():
    answers = request.form["answers"]
    answer_hash = hashlib.sha256(answers.encode()).hexdigest()

    tx = academic_registry.functions.storeQuizSubmission(
        answer_hash
    ).transact({"from": w3.eth.accounts[1]})

    return render_template(
        "student_portal.html",
        quiz_tx=tx.hex()
    )


# ---------------- FINANCIAL OFFICE ----------------

@app.route("/finance")
def finance():
    return render_template("finance_portal.html")


@app.route("/finance/charge", methods=["POST"])
def finance_charge():
    wallet = request.form["wallet"]
    amount = int(request.form["amount"])

    tx = cmu_token.functions.mint(
        wallet,
        amount
    ).transact({"from": w3.eth.accounts[0]})

    return render_template(
        "finance_portal.html",
        invoice_tx=tx.hex()
    )


if __name__ == "__main__":
    app.run(debug=True)
