import openai

import yaml

with open("config.yaml") as f:
    config = yaml.load(f, Loader=yaml.FullLoader)
openai.api_key = config["openai_key"]


def chat(question, contexts , loadchat):
    con = ""
    oldchat = "the conversation : \n"
    for i in loadchat:
        oldchat +=  i.get("rol") + ": " + i.get("content") + "\n"
    for i in contexts:
        con = con+ " \n "+ str(i).replace("\n" , " \n ")
    prompt = "you are a moroccon   chatbot comunicat with users in french and you must" \
             " reply in french , and you reply from the  document of marrocan law named 'morrocan law v3' , the " \
             "question and the contexts is about marrocan law you must reply from the " \
             "context  , please read the context " \
             ":<< " + con + " >>. "+oldchat+"user : " + question + " \nassistance: "
    response = openai.Completion.create(
        engine="text-davinci-003",
        prompt=prompt,
        max_tokens=2000
    )
    answer = response.choices[0].text.strip()
    return answer
