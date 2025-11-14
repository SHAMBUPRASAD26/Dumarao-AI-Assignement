

def parse_query_rule_based(q: str):
    return {"intent": "fallback"}

def execute(parsed, df, admin):
    return {"message": "Rule-based engine not used anymore.", "data": None}
