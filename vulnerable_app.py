from flask import Flask, request, render_template_string

app = Flask(__name__)

HOME = '''
<!DOCTYPE html>
<html>
<head>
    <title>Vulnerable Test App</title>
    <style>
        body { font-family: Arial; background: #f0f0f0; padding: 50px; }
        .container { background: white; padding: 30px; border-radius: 10px; max-width: 500px; margin: 0 auto; }
        input { width: 100%; padding: 10px; margin: 10px 0; border: 1px solid #ddd; border-radius: 5px; box-sizing: border-box; }
        button { width: 100%; padding: 10px; background: #007bff; color: white; border: none; border-radius: 5px; cursor: pointer; }
        .message { color: red; margin: 10px 0; }
    </style>
</head>
<body>
    <div class="container">
        <h2>Test Login (Vulnerable)</h2>
        <form method="POST">
            <input type="text" name="username" placeholder="Username" required>
            <input type="password" name="password" placeholder="Password" required>
            <button type="submit">Login</button>
        </form>
        {% if message %}
        <div class="message">{{ message|safe }}</div>
        {% endif %}
        <br>
        <a href="/search?q=test">Test Search</a>
    </div>
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def login():
    message = ""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        # Vulnerable to SQL Injection
        if "' OR '1'='1" in username or "' OR '1'='1" in password:
            message = "SQL syntax error near username='" + username + "'"
        else:
            message = f"Login failed for: {username}"
    
    return render_template_string(HOME, message=message)

@app.route('/search')
def search():
    query = request.args.get('q', '')
    # Vulnerable to XSS
    return f'<h2>Search Results for: {query}</h2><a href="/">Back</a>'

if __name__ == '__main__':
    print("🔓 VULNERABLE TEST APP RUNNING")
    print("URL: http://localhost:5000")
    print("=" * 50)
    app.run(debug=True, port=5000)