import pandas as pd
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np


class SemanticEngine:
    def __init__(self, df: pd.DataFrame):
        self.df = df
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

        
        self.columns = list(df.columns)
        self.col_embeddings = self.model.encode(self.columns)

    
    def find_best_column(self, query: str):
        q_embed = self.model.encode([query])
        sims = cosine_similarity(q_embed, self.col_embeddings)[0]
        idx = np.argmax(sims)
        return self.columns[idx], sims[idx]

  
    def detect_intent(self, query: str):
        q = query.lower()

        if "how many" in q or "count" in q:
            return "count"

        if "not submit" in q or "pending" in q or "incomplete" in q or "missing" in q:
            return "homework_false"

        if "submit" in q or "submitted" in q or "complete" in q or "completed" in q:
            return "homework_true"

        if "performance" in q or "score" in q or "quiz" in q:
            return "performance"

        return "list"  

   
    def query(self, question: str, admin):
        intent = self.detect_intent(question)
        best_col, confidence = self.find_best_column(question)

      
        df_filtered = self.df[
            (self.df["grade"].astype(str).isin(admin.grades)) &
            (self.df["class_section"].astype(str).isin(admin.class_sections)) &
            (self.df["region"].astype(str).isin(admin.regions))
        ]

      
        if intent == "homework_false":
            df_filtered = df_filtered[df_filtered["homework_submitted"] == False]
            return "Students who have NOT submitted homework", df_filtered

    \
        if intent == "homework_true":
            df_filtered = df_filtered[df_filtered["homework_submitted"] == True]
            return "Students who HAVE submitted homework", df_filtered

     
        if intent == "performance":
            return "Student Quiz Performance", df_filtered[
                ["student_id", "name", "grade", "quiz_score", "quiz_date"]
            ]

       
        if intent == "count":
            return f"Total students: {len(df_filtered)}", df_filtered

        
        return f"Showing results related to '{best_col}'", df_filtered
