from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import pandas as pd
import recommender as recommender  # rename to match your file

app = Flask(__name__)
CORS(app)

recipes_df = pd.read_csv('/Users/seanrowland/Desktop/Seminar/RecRec/data/Recipes_w_images_and_features.csv')  # load once at startup

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/recommend', methods=['POST'])
def recommend():
    data = request.json

    priorities = [
        data['taste'],
        data['onhand'],
        data['cost'],
        data['time']
    ]

    taste_prefs = {
        'spice':  data.get('spice', 0),
        'sweet':  data.get('sweet', 0),
        'cream': data.get('creamy', 0),
        'crisp': data.get('crispy', 0),
        'acid':   data.get('acid', 0)
    }

    onhand = {
        item.get('name', '').strip(): item.get('priority', 0)
        for item in data.get('ingredients', [])
        if isinstance(item, dict) and item.get('name')
    }

    results = recommender.recommend_recipe(priorities, taste_prefs, onhand, recipes_df.copy())
    results = results.rename(columns={'Title': 'name'})

    return jsonify(results[['name', 'final_score']].to_dict(orient='records'))

if __name__ == '__main__':
    app.run(debug=True, port=5001)