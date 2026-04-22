from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
app.secret_key = 'google-style-secret-key' # In production, use a secure random key

# Mock user data
USER_DATA = {
    "admin@example.com": "password123"
}

# Ruta principal: muestra la página de inicio si el usuario está autenticado, de lo contrario redirige al login.
@app.route('/')
def index():
    if 'user' in session:
        return render_template('index.html', user=session['user'])
    return redirect(url_for('login'))

# Ruta de login: maneja la autenticación de usuarios (GET para mostrar el formulario, POST para validar).
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        if email in USER_DATA and USER_DATA[email] == password:
            session['user'] = email
            return redirect(url_for('index'))
        else:
            flash('Invalid email or password')
            
    return render_template('login.html')

# Ruta de logout: elimina al usuario de la sesión y redirige a la página de login.
@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True, port=5000)
