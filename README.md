# NLP to SQL Chatbot

## Project Goal
Convert Natural language queries to MYSQL queries and fetch data from database using GenAI.

## Tech Stack
- FastAPI
- MySQL
- Groq / OpenAI
- Python

## Run Project
```bash
pip install -r requirements.txt
python -m uvicorn main:app --reload

## .env File
GROQ_API_KEY = <>
MYSQL_HOST = <>
MYSQL_USER = <>
MYSQL_PASSWORD = <>
MYSQL_DATABASE = <>
MYSQL_DIALECT = <>
