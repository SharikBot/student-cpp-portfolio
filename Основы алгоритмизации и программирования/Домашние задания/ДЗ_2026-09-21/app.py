from flask import Flask, render_template, request, session, redirect, abort
import secrets, os
app = Flask(__name__)
app.secret_key = os.getenv('APP_KEY') or secrets.token_hex(32)

goods = {'Чай':(230,'Напитки'),'Кофе':(460,'Напитки'),'Печенье':(95,'Выпечка')}
@app.route('/',methods=['GET','POST'])
def index():
    cart = session.get('cart',{})
    if request.method=='POST':
        name=request.form.get('name')
        action=request.form['action']
        if action=='clear':
            cart.clear()
        elif name not in goods:
            abort(400)
        elif action=='add':
            cart[name]=cart.get(name,0)+1
        else:
            cart.pop(name,None)
        session['cart']=cart
        return redirect('/')
    return render_template('index.html',goods=goods,cart=cart,total=sum(goods[k][0]*v for k,v in cart.items()),count=sum(cart.values()))

if __name__ == '__main__':
    app.run()
