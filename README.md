# 🍳 Recipe Finder - Powered by Exa API

A beautiful web application that helps you discover amazing recipes using the Exa AI search API. Simply enter a dish name and get detailed recipes from across the web!

## ✨ Features

- **Simple Search Interface**: Clean and intuitive UI for searching recipes
- **Powered by Exa AI**: Uses advanced AI search to find the best recipe content
- **Real-time Results**: Get instant recipe suggestions with detailed instructions
- **Responsive Design**: Works perfectly on desktop and mobile devices
- **Direct Links**: Each recipe links directly to the source for full instructions

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Installation

1. Clone this repository:
```bash
git clone https://github.com/upsckannaujtimes-hash/recipe-finder-exa.git
cd recipe-finder-exa
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python app.py
```

4. Open your browser and navigate to:
```
http://localhost:5000
```

## 📖 How to Use

1. Enter a dish name in the search box (e.g., "pasta carbonara", "chicken curry", "chocolate cake")
2. Click the "Search" button
3. Browse through the recipe results
4. Click on any recipe title to view the full recipe on the original website

## 🛠️ Technology Stack

- **Backend**: Flask (Python web framework)
- **API**: Exa AI Search API
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Design**: Modern gradient UI with smooth animations

## 📦 Project Structure

```
recipe-finder-exa/
├── app.py                 # Flask backend application
├── templates/
│   └── index.html        # Frontend HTML template
├── requirements.txt      # Python dependencies
└── README.md            # Project documentation
```

## 🔑 API Configuration

The application uses the Exa API for searching recipes. The API key is configured in `app.py`:

```python
exa = Exa(api_key="180f1df4-6735-4b23-8844-7afb6640266e")
```

**Note**: For production use, it's recommended to store the API key in environment variables:

```python
import os
exa = Exa(api_key=os.getenv('EXA_API_KEY'))
```

## 🎨 Features in Detail

### Search Functionality
- Searches for recipes using natural language queries
- Returns top 5 most relevant results
- Displays recipe title, preview text, and source

### User Interface
- Beautiful gradient background
- Smooth animations and hover effects
- Loading spinner during search
- Error handling with user-friendly messages
- Responsive card-based layout for results

## 🔧 Customization

You can customize the search parameters in `app.py`:

```python
result = exa.search_and_contents(
    query,
    text=True,
    type="auto",
    num_results=5  # Change this to get more/fewer results
)
```

## 📝 Example Queries

Try searching for:
- "chocolate chip cookies"
- "chicken tikka masala"
- "vegan buddha bowl"
- "homemade pizza dough"
- "tiramisu recipe"

## 🤝 Contributing

Feel free to fork this repository and submit pull requests. For major changes, please open an issue first to discuss what you would like to change.

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- Built with [Exa API](https://exa.ai/) for powerful AI-driven search
- Flask framework for rapid web development
- Modern CSS gradients for beautiful UI

## 📧 Contact

For questions or feedback, please open an issue on GitHub.

---

**Enjoy discovering new recipes! 🍽️**
