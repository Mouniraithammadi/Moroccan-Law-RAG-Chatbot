import array

from fastapi import FastAPI
from main import  getReply
app = FastAPI()
# from main import chat
# define your chat function here
def chat(q: str, dictt: dict) -> str:
    # your implementation here
    return "Hello, you said: " + q

@app.post("/chatbot")
async def chatbot_endpoint(q: str, contexts: dict):

    response = getReply(q, contexts.get("data"))
    return {"response": response}

"""
("

 "{"data" : [    { rol : "user"  ,    content : "hi!"} ,   {rol : "assistance"  , "content"}]})"""
data = []
data2 = [{"audio_path" : data[1][i] , "transcription":data[0][1]} for i in range(len(data[0]))]