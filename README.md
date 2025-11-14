Dumroo Admin – AI Semantic Query System
Natural Language Querying + Role-Based Access + Offline Semantic Engine

This project implements an AI-driven natural language query system that allows Dumroo Admin Panel users to query student data using simple English. The system:

1. Understands ANY natural question

2. Fetches results from a structured CSV dataset

3. Enforces admin access scope (grade, class, region)

4. Implements semantic meaning detection using embeddings

5. Works completely offline (no OpenAI API required)

6. Provides both CLI and Streamlit UI interfaces

This assignment meets all requirements of the Dumroo.ai AI Developer Task.

 Features
 1. Natural Language Querying

Admins can ask questions like:

“Who did not submit the homework?”

“How many students are there?”

“Show performance for grade 8.”

“List students from class A.”

“How many completed homework?”

The system understands the intent using a semantic meaning engine — not keyword matching.

 2. Semantic AI Engine (Offline)

Powered by:

SentenceTransformers (MiniLM-L6-v2)

Cosine similarity

Column-based semantic matching

This engine maps any question → most relevant data fields → interprets intent → returns correct results.

No LLM or API usage.

 3. Role-Based Access Control (RBAC)

Admins ONLY see data within:

Allowed Grades

Allowed Classes

Allowed Regions

Example:
Admin with access to grade 8, class A, region North cannot view any outside data.

 4. Streamlit UI

A simple, clean UI where admins:

✔ Select their scope
✔ Ask questions
✔ Receive filtered results instantly

Run using:

streamlit run app/ui.py

 5. CLI Mode
python -m app.main


Type queries directly into terminal.

📂 Project Structure
dumroo-ai-assignment/
│
├── app/
│   ├── semantic_engine.py        # Core Semantic AI Logic
│   ├── semantic_query.py         # Wrapper for semantic execution
│   ├── ui.py                     # Streamlit UI
│   ├── main.py                   # CLI interface
│   ├── role.py                   # Admin role definitions
│   ├── qa.py                     # (Minimal fallback)
│   └── __init__.py
│
├── data/
│   └── students.csv              # Dataset used for querying
│
├── venv/ (optional)
│
├── requirements.txt
└── README.md

 Dataset Used (students.csv)

Fields include:

student_id

name

grade

class_section

region

homework_submitted

last_activity_date

quiz_date

quiz_score

You can extend the CSV to include more fields (attendance, fees, etc.).

⚙️ Installation & Setup
1️ Clone the Repository
git clone https://github.com/YOUR_USER/dumroo-ai-assignment.git
cd dumroo-ai-assignment

2️ Create a Virtual Environment (Windows)
python -m venv venv
venv\Scripts\activate

(Mac/Linux)
python3 -m venv venv
source venv/bin/activate

3️ Install Dependencies
pip install -r requirements.txt

requirements.txt example:
pandas
numpy
scikit-learn
sentence-transformers
streamlit
python-dotenv

▶ Running the System:
A. Run UI
streamlit run app/ui.py


Browser opens automatically on:

http://localhost:8501

B. Run in CLI
python -m app.main

 Example Queries:

The system understands almost ANY natural question:

Homework Queries

"Who did not submit homework?"

"How many students completed homework?"

Performance Queries

"Show performance of grade 8."

"Quiz scores for class A."

Generic Queries

"How many students are there?"

"List all students."

"Show data for region north."

Semantic Queries

"students missing homework"

"not completed task"

"pending assignments"
(✔ still understood through semantic mapping)

 How It Works (Semantic Engine):
Step 1 — Embedding Understanding

SentenceTransformers converts:

"who did not submit homework"


into a vector.

Step 2 — Column Meaning Matching

Matches question → best column (e.g., "homework_submitted")

Step 3 — Intent Detection

Detects:

count

list

homework_true

homework_false

performance

generic list

Step 4 — RBAC Filtering

Applies admin’s allowed grades/classes/regions.

Step 5 — Return Clean Results

UI shows correct filtered DataFrame.

 Possible Extensions:

Optional future improvements:

Follow-up conversation memory

Support for multiple CSV datasets

Chatbot-style interface

Export results to CSV

Automatic chart generation (Bar/Pie charts)

Add more intents (attendance, fees, progress, etc.)

 Author:

Shambu Prasad Jakka
AI Developer — Dumroo Assignment
Tech Stack: Python, Streamlit, SentenceTransformers, Pandas
