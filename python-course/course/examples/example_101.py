# Example for Level 101: Minimal Flask news app
from flask import Flask, render_template_string

app = Flask(__name__)

NEWS = [
    {'title': 'Python Course launches', 'summary': 'This is a demo news item.'},
    {'title': 'Learn Games', 'summary': 'Start making 2D games soon.'},
]

TEMPLATE = '''
<!doctype html>
<title>Local News</title>
<h1>Local News demo</h1>
<ul>
{% for item in news %}
  <li><strong>{{item.title}}</strong>: {{item.summary}}</li>
{% endfor %}
</ul>
'''

@app.route('/')
def index():
    return render_template_string(TEMPLATE, news=NEWS)

if __name__ == '__main__':
    app.run(debug=True)
