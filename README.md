# AIGD

> AIGD is an AI chat for the Godot Engine, built with Python. It enables interactive conversations with AI to assist in game development and automation workflows.




## Features
- 🤖 Interactive AI chat functionality
- 💬 Natural language command processing
- ⚡ Fast and efficient request handling
- 🧩 system prompt optimized for Godot development.
- 🐍 Built entirely with Python

## Tech Stack
- Python
- FastAPI
- SQLite
- Pydantic
- Groq
- python-dotenv
- Uvicorn

## Database Design & Integrity
### Conversations
* id
* title

### Messages
* id
* id_con
* role
* content

## API Endpoints

| Method | Endpoint |
| -------- | -------- |
| POST  | /send_message  |
| POST  | /create_con  |
| GET  | /get_messages  |
| GET  | /get_cons  |
| DELETE  | /delete_con/{id_con}  | 


## How to Run Locally

1. Clone the repository and enter its directory:
```
git clone https://github.com/ali-webdev12/AIGD.git
cd AIGD
```
2. Create and activate a virtual environment:
```
python -m venv .venv
```
```
# macOS/Linux
source .venv/bin/activate
```
```
# Windows
.venv\Scripts\activate
```
3. Install the dependencies:

```
pip install -r requirements.txt
```

4. Create a .env file in the project root and set a secret key:

```
GROQ_API_KEY=replace-with-api-key
```
Create API Key from : https://console.groq.com/keys

5. Start the Server:
```
uvicorn main:app --reload --host 127.0.0.1 --port 3000
```

The API documentation is available at http://127.0.0.1:3000/docs. The SQLite database and tables are initialized when the application starts.