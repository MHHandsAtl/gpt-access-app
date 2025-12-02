from flask import Flask, request, redirect, render_template, session
from werkzeug.security import check_password_hash

app = Flask(__name__)
app.secret_key = 'HiHelloYou'  # Replace with a strong secret key

# Replace with your hashed password (see Step 4 below)
PASSWORD_HASH = 'scrypt:32768:8:1$SYTGsF4XT393peSv$236678404d04277bf65b25437783288743ae5c560fbe809b8da9478b67fea4b80143088a0c7b16cd2d3d9aaeeffbbb9081a137c2a9ad1fbfd90b568ee86c8766'

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        password = request.form['password']
        if check_password_hash(PASSWORD_HASH, password):
            session['authenticated'] = True
            return redirect('/chat')
    return render_template('login.html')

@app.route('/chat')
def chat():
    if not session.get('authenticated'):
        return redirect('/login')
    return render_template('chat.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)