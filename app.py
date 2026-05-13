from flask import Flask, render_template, request, jsonify
from recommender import recommend, suggest_titles, local_recommendations

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('home.html')


@app.route('/movies', methods=['GET', 'POST'])
def movies():
    results = []
    similar = []
    query = ""

    if request.method == 'POST':
        query = request.form.get('movie', '').strip()
        if query:
            results = recommend(query)
            if results and results[0].get("genre"):
                similar = local_recommendations(results[0]["genre"])

    return render_template('movies.html', results=results, similar=similar, query=query)


@app.route('/suggest')
def suggest():
    query = request.args.get('q', '').strip()
    if not query or len(query) < 2:
        return jsonify([])
    return jsonify(suggest_titles(query))


@app.route('/chatbot')
def chatbot():
    return render_template('chatbot.html')


@app.route('/get_response', methods=['POST'])
def get_response():
    user_input = request.json.get('message', '').lower()

    if "hello" in user_input or "hi" in user_input:
        reply = "Hey there! ⚡ How can I help you today?"
    elif "movie" in user_input:
        reply = "You can try the Movie Recommender 🎬 — just head to the Movies section!"
    elif "who are you" in user_input:
        reply = "I am your AI assistant 🤖 — built into AI Hub!"
    elif "help" in user_input:
        reply = "I can help you find movies 🎬, answer questions, and more. What do you need?"
    else:
        reply = "Hmm… interesting 👀 tell me more!"

    return jsonify({"reply": reply})


if __name__ == '__main__':
    app.run(debug=True)