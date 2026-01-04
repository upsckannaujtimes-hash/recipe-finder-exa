from flask import Flask, render_template, request, jsonify
from exa_py import Exa
import os

app = Flask(__name__)

# Initialize Exa with API key
exa = Exa(api_key="180f1df4-6735-4b23-8844-7afb6640266e")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search_recipe():
    try:
        data = request.get_json()
        dish_name = data.get('dish_name', '')
        
        if not dish_name:
            return jsonify({'error': 'Please enter a dish name'}), 400
        
        # Search for recipes using Exa API
        query = f"recipe for {dish_name}"
        result = exa.search_and_contents(
            query,
            text=True,
            type="auto",
            num_results=5
        )
        
        # Format results
        recipes = []
        for item in result.results:
            recipes.append({
                'title': item.title,
                'url': item.url,
                'text': item.text[:500] + '...' if len(item.text) > 500 else item.text,
                'author': getattr(item, 'author', 'Unknown')
            })
        
        return jsonify({'recipes': recipes, 'count': len(recipes)})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
