from flask import Flask, render_template, request, session, redirect, abort
import secrets, os
app = Flask(__name__)
app.secret_key = os.getenv('APP_KEY') or secrets.token_hex(32)

@app.get('/')
def index():
    session['count']=session.get('count',0)+1
    return render_template('index.html',count=session['count'])

@app.post('/reset')
def reset():
    session['count']=0
    return render_template('index.html',count=0)

if __name__ == '__main__':
    app.run()
