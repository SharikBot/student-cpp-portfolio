from flask import Flask, render_template, request, session, redirect, abort
import secrets, os
app = Flask(__name__)
app.secret_key = os.getenv('APP_KEY') or secrets.token_hex(32)

from datetime import datetime,timedelta
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import FlaskForm, CSRFProtect
from wtforms import StringField,TextAreaField,SelectField,DateTimeLocalField
from wtforms.validators import DataRequired,Length,ValidationError
app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///tasks.db'
db=SQLAlchemy(app)
CSRFProtect(app)

class Task(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    title=db.Column(db.String(200),nullable=False)
    description=db.Column(db.Text)
    priority=db.Column(db.String(10))
    deadline=db.Column(db.DateTime,nullable=False)
    is_done=db.Column(db.Boolean,default=False)
    created_at=db.Column(db.DateTime,default=datetime.now)

class Editor(FlaskForm):
    title=StringField('Задача',validators=[DataRequired(),Length(max=200)])
    description=TextAreaField('Описание')
    priority=SelectField('Приоритет',choices=['low','medium','high'],default='medium')
    deadline=DateTimeLocalField('Срок',format='%Y-%m-%dT%H:%M',validators=[DataRequired()])
    def validate_deadline(self,field):
        if field.data<datetime.now():
            raise ValidationError('Срок уже прошёл')

with app.app_context():
    db.create_all()

@app.route('/',methods=['GET','POST'])
@app.route('/edit/<int:i>',methods=['GET','POST'])
def index(i=None):
    task=db.get_or_404(Task,i) if i else Task()
    form=Editor(obj=task)
    if form.validate_on_submit():
        form.populate_obj(task)
        db.session.add(task)
        db.session.commit()
        return redirect('/')
    groups={k:[] for k in ['Просроченные','Сегодня','На этой неделе','Позже','Выполненные']}
    now=datetime.now()
    rows=Task.query.order_by(Task.deadline).all()
    for t in rows:
        day=t.deadline.date()
        key=('Выполненные' if t.is_done else 'Просроченные' if t.deadline<now else 'Сегодня' if day==now.date() else 'На этой неделе' if day<=now.date()+timedelta(days=6-now.weekday()) else 'Позже')
        groups[key].append(t)
    return render_template('index.html',form=form,groups=groups,total=len(rows))

@app.post('/change/<int:i>')
def change(i):
    task=db.get_or_404(Task,i)
    if request.form['action']=='delete':
        db.session.delete(task)
    else:
        task.is_done=not task.is_done
    db.session.commit()
    return redirect('/')

if __name__ == '__main__':
    app.run()
