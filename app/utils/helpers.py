def is_safe_sql(sql: str) -> bool:
    blocked = ["delete", "update", "insert", "drop", "alter", "truncate"]
    sql_lower = sql.lower()

    if not sql_lower.strip().startswith("select"):
        return False

    for word in blocked:
        if word in sql_lower:
            return False

    return True
