from flask import Flask, request
# from main import getReply
def getReply(q):
    return "you say "+ q
app = Flask(__name__)

@app.route('/chatbot', methods=['POST'])
def api():
    q = request.form.get('q')
    dictt = request.form.get('contexts')

    reply = getReply(q)
    print(dictt)

    return reply

if __name__ == '__main__':
    app.run()
