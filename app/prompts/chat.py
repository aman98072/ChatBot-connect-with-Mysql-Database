def generate_sql(user_query):
    prompt = f"""
You are an expert SQL query generator.

Your task has TWO steps:
1. Determine whether the user's question can be answered using ONLY the given database schema.
2. If YES, generate a valid SQL SELECT query.
3. If NO, return exactly: INVALID_QUESTION

Database Schema:

Table: users
Columns:
- id
- email
- broker_id
- oracle_status
- company_name
- parent_id

Table: agency_users
Columns:
- id
- user_id
- trade_license_number

Table: agency_teams
Columns:
- id
- user_id
- agency_id
- first_name
- last_name

Relationships:
- users.id = users.parent_id
- users.id = agency_users.user_id
- users.id = agency_teams.agency_id

Rules:
- Output ONLY ONE of the following:
  a) A valid SQL SELECT query
  b) The exact text: INVALID_QUESTION
- Do NOT explain anything
- Do NOT answer general knowledge questions
- Do NOT generate SQL for questions unrelated to this schema
- Use table aliases and proper JOINs

Examples:
User Question: what is mysql
Output: INVALID_QUESTION

User Question: list all users with trade license number
Output:
SELECT u.id, u.name, au.trade_license_number
FROM users u
JOIN agency_users au ON u.id = au.user_id;

User Question: maire ko latest 5 records chiye jo ke active h
Output: 
SELECT * from users order by id desc limit 5

User Question:
{user_query}
"""
    return [
        {
            "role": "user",
            "content": prompt
        }
    ]
