from flask import Flask, render_template_string, request
from latest_ai_development.crew import LatestAiDevelopment
from datetime import datetime

app = Flask(__name__)

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Nusaybah AI Assistant</title>
    <style>
        body { font-family: Arial, sans-serif; background: #f7f7f7; margin: 0; padding: 0; }
        .container { max-width: 600px; margin: 40px auto; background: #fff; padding: 30px; border-radius: 8px; box-shadow: 0 2px 8px #ccc; }
        h1 { color: #2c3e50; }
        textarea { width: 100%; height: 80px; margin-bottom: 10px; }
        button { background: #2980b9; color: #fff; border: none; padding: 10px 20px; border-radius: 4px; cursor: pointer; }
        .output { margin-top: 20px; background: #f0f0f0; padding: 15px; border-radius: 6px; }
    </style>
</head>
<body>
    <div class="container">
        <h1>Nusaybah AI Assistant</h1>
        <form method="post">
            <label for="topic">Topic:</label>
            <textarea name="topic" id="topic" placeholder="Enter your topic here">{{ topic }}</textarea>
            <button type="submit">Run Crew</button>
        </form>
        {% if output %}
        <div class="output">
            <h2>Result:</h2>
            <pre>{{ output }}</pre>
        </div>
        {% endif %}
    </div>
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def index():
    output = None
    topic = ''
    if request.method == 'POST':
        topic = request.form.get('topic', 'AI LLMs')
        inputs = {
            'topic': topic,
            'current_year': str(datetime.now().year)
        }
        try:
            result = LatestAiDevelopment().crew().kickoff(inputs=inputs)
            output = str(result)
        except Exception as e:
            output = f"Error: {e}"
    return render_template_string(HTML_TEMPLATE, output=output, topic=topic)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
