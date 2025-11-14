import os
import pandas as pd
from app.semantic_engine import SemanticEngine

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "students.csv")

df_cached = None
engine_cached = None


def load_engine():
    global df_cached, engine_cached

    if df_cached is None:
        df_cached = pd.read_csv(DATA_PATH)
        df_cached["homework_submitted"] = df_cached["homework_submitted"].map(
            {True: True, False: False, "True": True, "False": False}
        )

    if engine_cached is None:
        engine_cached = SemanticEngine(df_cached)

    return engine_cached, df_cached


def semantic_search_and_parse(query, admin):
    engine, df = load_engine()
    message, data = engine.query(query, admin)
    return {"message": message, "data": data}
