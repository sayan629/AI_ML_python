<div align="center">

![Banner](https://capsule-render.vercel.app/api?type=waving&color=0:0f2027,50:2c5364,100:4a90e2&height=220&section=header&text=WORKING%20WITH%20FLASK&fontSize=48&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=From%20Hello%20World%20to%20an%20AI%20Assistant&descSize=18&descAlignY=60)

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-000000?style=for-the-badge&logo=flask&logoColor=white)
![Jinja2](https://img.shields.io/badge/Jinja2-Templating-B41717?style=for-the-badge&logo=jinja&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-API-F55036?style=for-the-badge)

**A hands-on journey through Flask, finished with a real AI Assistant powered by the Groq API.**

[📘 Flask Documentation](https://flask.palletsprojects.com/en/stable/) · [👤 Author](#-author)

</div>

---

## 📖 About

This repository documents my journey of learning **Flask**, the lightweight Python web framework. I worked through the core concepts step by step, from a simple "Hello World" route to templates, forms, JSON APIs and Jinja2 inheritance.

To put everything into practice, I completed a small project: an **AI Assistant built with Flask and the Groq API**.

---

## 🤖 Project: AI Personal Assistant

A simple web app where you type a question and get an AI-generated answer. Flask serves the page and handles the request, and the Groq API generates the response.

<div align="center">

![AI Personal Assistant](assets/ai-personal-assistant.png)

</div>

### How it works

1. The user types a question into the form and clicks **Ask**.
2. Flask receives the input in a route.
3. The app sends the prompt to the **Groq API**.
4. The AI's answer is returned and shown on the page.

---

## 🗂️ What I Learned

| # | Topic | Role in Flask |
|---|-------|---------------|
| 1 | **Introduction to Flask** | Flask is a Python framework for building web applications. A route maps a URL (an endpoint) to a Python function that returns the response. |
| 2 | **Rendering Templates & Static Files** | `render_template()` returns HTML files from the `templates/` folder, which Jinja2 processes. CSS, JS, fonts and PDFs live in the `static/` folder. |
| 3 | **Changing Default Structure** | The default folders can be renamed, for example `Flask(__name__, static_folder="assets", static_url_path="/assets")`. `url_for()` builds URLs dynamically from function names instead of hardcoding them. |
| 4 | **Handling Forms** | `GET` loads an empty form page, and `POST` sends the form data to Flask. Read the data with `request.form.get()`. |
| 5 | **Query Strings** | Key-value pairs appended to a URL (`/search?q=flask&page=2`) to send extra data to the server. Read them with `request.args.get()`. |
| 6 | **APIs with JSON** | `jsonify()` converts Python dicts or lists into JSON responses. `request.get_json()` receives JSON data, and status codes like `200` (OK) and `201` (Created) describe the result. |
| 7 | **Jinja2 Templating** | Embeds Python-like logic in HTML with variables `{{ }}`, `if` conditions, `for` loops and filters such as `{{ name \| upper }}`. |
| 8 | **Templating Inheritance** | A parent `base.html` defines the layout once, and child templates use `{% extends %}` and `{% block %}` to fill in their own content. |
| 9 | **Message Flashing & Redirects** | `flash()` shows a one-time notification (such as "Login done") that disappears on refresh, and it needs a `secret_key`. `redirect()` sends the user to a different URL. |
| 10 | **Deploying AI Assistants** | Connecting Flask to an LLM API (Groq) to build and ship an AI-powered assistant. |

---

## 🚀 Quick Start

### 1. Install Flask

```bash
pip install flask
```

### 2. Minimal app

```python
from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<p>Hello World!</p>"

if __name__ == "__main__":
    app.run(debug=True)
```

### 3. Run it

```bash
python main.py
# or
flask --app main run --debug
```

---

## 📁 Default Project Structure

```
myFlaskJourney/
├── main.py
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── app.js
```

---

## 🧩 Key Snippets

<details>
<summary><b>Jinja2 template inheritance</b></summary>

**`base.html`** (parent)

```html
<!DOCTYPE html>
<html>
<head>
  <title>{% block title %}MyApp{% endblock %}</title>
</head>
<body>
  <nav>Home | About</nav>
  <main>{% block content %}{% endblock %}</main>
  <footer>© 2026</footer>
</body>
</html>
```

**`home.html`** (child)

```html
{% extends "base.html" %}
{% block title %}Home Page{% endblock %}
{% block content %}
  <h1>Welcome</h1>
  <p>This content</p>
{% endblock %}
```
</details>

<details>
<summary><b>Handling forms (GET & POST)</b></summary>

```python
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = request.form.get("username")
        return f"Hello, {user}"
    return render_template("login.html")
```
</details>

<details>
<summary><b>Query strings & JSON API</b></summary>

```python
from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/search")
def search():
    query = request.args.get("q")
    page = request.args.get("page", 1)   # default if missing
    return jsonify({"q": query, "page": page})

@app.route("/api/users", methods=["POST"])
def create_user():
    data = request.get_json()
    name = data.get("name")
    return jsonify({"message": f"Created {name}"}), 201
```
</details>

<details>
<summary><b>Message flashing & redirects</b></summary>

```python
from flask import Flask, flash, redirect, url_for

app = Flask(__name__)
app.secret_key = "your-secret-key"   # required for flash()

@app.route("/do-login")
def do_login():
    flash("Login done.")
    return redirect(url_for("home"))
```
</details>

---

## 🔗 Resources

- 📘 [Official Flask Documentation](https://flask.palletsprojects.com/en/stable/)

---

## 👤 Author

<div align="center">

**Sayan Pal**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Sayan%20Pal-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/sayanpal04/)

⭐ If you found this helpful, consider giving the repo a star!

![Footer](https://capsule-render.vercel.app/api?type=waving&color=0:4a90e2,100:0f2027&height=100&section=footer)

</div>
