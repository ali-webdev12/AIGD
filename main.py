# uvicorn main:app --reload --host 127.0.0.1 --port 3000
import os
from dotenv import load_dotenv
from fastapi import FastAPI, Query, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from groq import Groq
import database
from config import system_promt

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"], allow_credentials=True )
load_dotenv()


class ClintMessage(BaseModel):
    model : str
    history : list[dict]
    clint_message : str
    id_con : int



# AI Chat

aiGroq = Groq(api_key=os.getenv("GROQ_API_KEY"))

def chat_completion(full_message : list) -> str:
    completion = aiGroq.chat.completions.create(
        messages=[
            {
                "role" : "system",
                "content" : system_promt
            }, 
            *full_message
        ],
        model="openai/gpt-oss-120b",
        temperature=0.7,
        max_completion_tokens=2024,
        top_p=1,
    ).choices[0].message.content
    return completion

# End point and API

@app.post("/send_message")
def endpont_input(input : ClintMessage):

    user_msg : dict = { "role" : "user", "content" : input.clint_message}
    full_message : list = input.history
    full_message.append(user_msg)

    try:
        reply : str = chat_completion(full_message)
        assistant_msg = { "role" : "assistant", "content" : reply}

    
        new_message : list = [
        (input.id_con, user_msg["role"], user_msg["content"]),
        (input.id_con, assistant_msg["role"], assistant_msg["content"])
    ]

        database.add_message(new_message)
    except:
        reply : str = "مشكلة في انشاء الرد"
        raise HTTPException(status_code=502,detail=reply)

    return {"reply" : reply}


@app.post("/create_con")
def create_conversations():
    new_id : int = database.create_conversation("محادثة")
    return {"id_con": new_id}

@app.get("/get_messages")
def get_messages(id_con : int):
    messages : list = database.get_messages(id_con)
    return {"messages": messages}

@app.get("/get_cons")
def get_conversations():
    return {"cons" : database.get_conversations()}

@app.delete("/delete_con/{id_con}")
def delete_conversation(id_con : int):
    if not any(con["id"] == id_con for con in database.get_conversations()):
        raise HTTPException(status_code=404, detail=f"id {id_con} is not found in db")
    database.delete_conversation(id_con)
    return {"reply" : f"delete con : {id_con}"}

hi
#git add . && git commit -m "update" && git push