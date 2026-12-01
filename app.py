from flask import Flask,session,redirect,render_template,request
import sqlite3
from ingest import ingest
from query_rewritter import query_rewritter
from chatbot import get_answer
import os




app = Flask(__name__)

@app.route('/')
def input_file():
     return render_template('input.html')

@app.route('/chats')
def chats():

    conn = sqlite3.connect('history.db')
    cur = conn.cursor()

    cur.execute('''
        CREATE TABLE IF NOT EXISTS history(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT,
            answer TEXT
        )
    ''')

    cur.execute('SELECT * FROM history')
    hist = cur.fetchall()

    history = ''

    for x in hist:
        history += 'USER: ' + x[1] + '\n'
        history += 'BOT: ' + x[2] + '\n'

    conn.close()

    return render_template('index.html', history=history)


@app.route("/upload", methods=["POST"])
def upload():
    
      file = request.files["file"]

      file.save("uploaded.pdf")

      ingest("uploaded.pdf")

      return redirect("/chats")


@app.route('/chat',methods =['POST'])
def chat():
         question = request.form['question']

         conn = sqlite3.connect('history.db')
         cur = conn.cursor()
     
         cur.execute('''
             CREATE TABLE IF NOT EXISTS history(
                 id INTEGER PRIMARY KEY AUTOINCREMENT,
                 question TEXT,
                 answer TEXT
             )
         ''')
     
         cur.execute('''
         
         SELECT * FROM history
         
         ''')
         hist = cur.fetchall()
     
         history = ''
     
         for x in hist:
             history += 'USER: ' + x[1] + '\n'
             history += 'BOT: ' + x[2] + '\n'
     

     
         if history != '':
            m_question = query_rewritter(history,question)
            answer = get_answer(m_question)
         else:
              answer = get_answer(question)
         cur.execute("""
                 INSERT INTO history (question, answer)
                  VALUES (?, ?)
               """, (question, answer))

         conn.commit()
         conn.close()
         return redirect('/chats')


@app.route('/newPDF',methods = ["POST"])
def newPDF():
    if os.path.exists("history.db"):
        os.remove("history.db")

    return redirect("/")


if __name__ == "__main__":
    app.run(debug = True)
  