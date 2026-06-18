# AI SQL Agent

AI SQL Agent is an intelligent backend application that converts natural language queries into safe SQL queries using a Large Language Model (LLM), executes them on a MySQL database, validates query safety, and returns structured results through a FastAPI backend.

The system allows users to interact with relational databases using plain English without writing SQL manually.

---

## Overview

This project combines Large Language Models with database systems to create an intelligent SQL assistant.

A user enters a question in natural language such as:

```text
Show employees with salary above 50000
```

The system:

1. Converts the English query into SQL using an LLM  
2. Validates the generated SQL for security  
3. Prevents dangerous operations such as DELETE, DROP, UPDATE, ALTER  
4. Executes only safe SQL queries on MySQL  
5. Returns structured results through an API  
6. Displays results in a frontend interface  

---

## Key Features

- Natural Language to SQL conversion using LLM
- Secure SQL query validation layer
- Prevention of dangerous database operations
- Automatic SQL correction when execution fails
- FastAPI REST API backend
- MySQL database integration
- Session based query memory
- Frontend interface using HTML, CSS and JavaScript
- Dockerized backend deployment
- Modular backend architecture for scalability

---

## Tech Stack

### Backend
- Python
- FastAPI
- Uvicorn

### AI / LLM
- LangChain
- Groq API
- Prompt Engineering

### Database
- MySQL
- SQLAlchemy
- PyMySQL

### Frontend
- HTML
- CSS
- JavaScript

### Deployment / DevOps
- Docker
- Docker Compose

---

## System Architecture

```text
+-----------------------+
|   Frontend (HTML/JS) |
| User enters question |
+----------+------------+
           |
           v
+-----------------------+
|    FastAPI Backend    |
|    API receives text |
+----------+------------+
           |
           v
+-----------------------+
|      SQL Agent        |
| Orchestrates process |
+----------+------------+
           |
           v
+-----------------------+
|       LLM Layer       |
| Converts text to SQL |
|  using LangChain +   |
|       Groq API       |
+----------+------------+
           |
           v
+-----------------------+
|   SQL Validator       |
| Blocks dangerous SQL |
| (DROP, DELETE etc.)  |
+----------+------------+
           |
           v
+-----------------------+
|    Query Executor     |
| Executes SQL safely   |
+----------+------------+
           |
           v
+-----------------------+
|    MySQL Database     |
| Returns query result  |
+-----------------------+
```

---

## Project Structure

```text
ai-sql-agent/
│
├── app/
│   │
│   ├── agents/
│   │   └── sql_agent.py
│   │
│   ├── api/
│   │   └── routes.py
│   │
│   ├── database/
│   │   └── connection.py
│   │
│   ├── llm/
│   │   ├── llm.py
│   │   ├── prompts.py
│   │   ├── chain.py
│   │   ├── fix_chain.py
│   │   └── fix_prompts.py
│   │
│   ├── models/
│   │   ├── request_models.py
│   │   └── response_models.py
│   │
│   ├── services/
│   │   ├── sql_executor.py
│   │   └── sql_validator.py
│   │
│   ├── config.py
│   └── main.py
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
└── README.md
```

---

## Request Flow

```text
User Query
   |
   v
Frontend Interface
   |
   v
FastAPI Endpoint (/query)
   |
   v
LLM Generates SQL
   |
   v
SQL Validation Layer
   |
   v
Safe Query Execution
   |
   v
MySQL Database
   |
   v
Structured Result Returned
   |
   v
Frontend Displays Output
```

---

## API Endpoint

### POST `/query`

Accepts a natural language query.

### Request Body

```json
{
  "session_id": "user1",
  "question": "Show employees with salary above 50000"
}
```

### Response

```json
{
  "sql": "SELECT * FROM employees WHERE salary > 50000;",
  "result": [
    {
      "id": 1,
      "name": "John",
      "salary": 60000
    }
  ]
}
```

---

## Security Layer

The system prevents execution of dangerous SQL operations.

Blocked queries:

```text
DELETE
DROP
UPDATE
ALTER
TRUNCATE
INSERT
```

Only safe read-only queries are executed.

Allowed:

```sql
SELECT * FROM employees;
```

Blocked:

```sql
DROP TABLE employees;
```

---

## Environment Variables

Create a `.env` file.

```env
GROQ_API_KEY=your_api_key

DB_HOST=host.docker.internal
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=company_db
```

---

## Installation

Clone repository

```bash
git clone https://github.com/your-username/ai-sql-agent.git
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run backend

```bash
uvicorn app.main:app --reload
```

---

## Docker Deployment

Build containers

```bash
docker compose build
```

Start application

```bash
docker compose up
```

---

## Future Improvements

- Support multiple database engines (PostgreSQL, SQL Server)
- Query history persistence
- User authentication
- Dashboard analytics
- Better context aware query generation
- Multi-table intelligent joins
- Full frontend deployment using Nginx

---

## Use Cases

- AI powered database assistants
- Natural language business analytics
- Query generation for non technical users
- Database exploration without SQL knowledge
- Internal enterprise analytics systems

---

## Author

Adithya A