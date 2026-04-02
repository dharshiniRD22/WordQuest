from flask import Flask, render_template, jsonify
import random
app = Flask(__name__)

synonym_words = [
    {"word": "Happy", "synonyms": ["Joyful", "Pleased", "Delighted", "Content"], "meaning": "Feeling or showing pleasure or contentment."},
    {"word": "Fast", "synonyms": ["Quick", "Rapid", "Swift", "Speedy"], "meaning": "Moving or capable of moving at high speed."},
    {"word": "Beautiful", "synonyms": ["Pretty", "Lovely", "Gorgeous", "Stunning"], "meaning": "Pleasing the senses or mind aesthetically."},
    {"word": "Smart", "synonyms": ["Intelligent", "Clever", "Bright", "Brilliant"], "meaning": "Having or showing a quick-witted intelligence."}
]

antonym_words = [
    {"word": "Hot", "antonyms": ["Cold", "Cool", "Icy", "Chilly"], "meaning": "Having a high temperature."},
    {"word": "Strong", "antonyms": ["Weak", "Fragile", "Feeble", "Delicate"], "meaning": "Having great physical power or force."},
    {"word": "Easy", "antonyms": ["Hard", "Difficult", "Challenging", "Tough"], "meaning": "Achieved without great effort."},
    {"word": "Young", "antonyms": ["Old", "Aged", "Elderly", "Ancient"], "meaning": "Having lived for only a short time."}
]
@app.route('/')
def front_page():
    return render_template('front_page.html')

@app.route('/synonym.html')
def synonym_game():
    return render_template('synonym.html')

@app.route('/antonym.html')
def antonym_game():
    return render_template('antonym.html')

@app.route('/api/synonym')
def get_synonym_word():
    return jsonify(random.choice(synonym_words))

@app.route('/api/antonym')
def get_antonym_word():
    return jsonify(random.choice(antonym_words))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
