from fastapi import HTTPException
from app.utils.helpers import is_safe_sql
from app.prompts.chat import generate_sql
from app.core.llm_client import llmResponse
from app.config.database import dbConn

def chat(text): 
    # generate prompt
    sql = generate_sql(text)
    sql = llmResponse(sql)
    print('sql query is :', sql)
    if (sql == 'chutiya h kya salle'):
        return {
            "sql": sql,
            "data": 'No data found'
        }

    # Step 2: SQL Safety Check
    if not is_safe_sql(sql):
        raise HTTPException(status_code = 400, detail = "Unsafe SQL detected")

    # Step 3: Execute SQL
    conn = dbConn()
    cursor = conn.cursor(dictionary = True)
    
    try:
        cursor.execute(sql)
        data = cursor.fetchall()
    except Exception as e:
        raise HTTPException(status_code = 500, detail = str(e))
    finally:
        cursor.close()
        conn.close()     
    
    return {
        "sql": sql,
        "data": data
    }