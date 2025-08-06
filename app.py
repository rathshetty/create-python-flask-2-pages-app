from flask import Flask, render_template, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    try:
        return render_template('index.html')
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/about')
def about():
    try:
        return render_template('about.html')
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)