from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    project_shown = None  # проект, который нужно показать
    feedback = None       # данные из формы обратной связи

    if request.method == 'POST':
        # Динамичные проекты
        if 'button_python' in request.form:
            project_shown = 'python'
        elif 'button_html' in request.form:
            project_shown = 'html'
        elif 'button_discord' in request.form:
            project_shown = 'discord'
        elif 'button_db' in request.form:
            project_shown = 'db'
        
        # Форма обратной связи
        if 'email' in request.form and 'text' in request.form:
            feedback = {
                'email': request.form['email'],
                'text': request.form['text']
            }

    return render_template('index.html', project_shown=project_shown, feedback=feedback)

if __name__ == "__main__":
    app.run(debug=True)