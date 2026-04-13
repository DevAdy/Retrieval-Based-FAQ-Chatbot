# Retrieval-Based FAQ Chatbot (Deep Learning)

An intelligent, aesthetically stunning Retrieval-Based FAQ Chatbot designed for an E-commerce platform. Developed by **Team Syndicate**.

Traditional chatbots often fail because they rely on exact keyword matches. This project uses **Deep Learning Text Embeddings** to understand the sematinc *meaning* behind a user's question, allowing customers to use entirely different phrasing and still retrieve the exact correct answer.

## 🚀 Features

- **Semantic Search Engine**: Powered by `sentence-transformers` (`all-MiniLM-L6-v2`), converting textual questions into 384-dimensional dense vectors.
- **Cosine Similarity Retrieval**: Uses PyTorch to rapidly compare the mathematical distance between the user input and 30+ pre-calculated FAQ entries.
- **Predictive Follow-Up Actions**: Intelligently supplies 3 related "next steps" right in the chat terminal based on the 2nd, 3rd, and 4th best similarity scores.
- **Lightning Fast Backend**: Built on FastAPI and Uvicorn.
- **Stunning UI**: Custom glassmorphism interface built purely with Vanilla CSS, featuring floating blob animations, sleek message transitions, and interactive chat layout.

## 🛠 Technology Stack
- **Python 3.12+**
- **PyTorch** & **Sentence Transformers** (Hugging Face)
- **FastAPI**
- **HTML5, CSS3, ES6 Javascript**

## 💻 Installation

1. **Clone the repository**
   ```bash
   git clone <your-github-repo-url>
   cd faq-chatbot
   ```

2. **Install the dependencies**
   ```bash
   pip install -r requirements.txt
   ```
   *(Note: You can optionally set up a python virtual environment `python -m venv .venv` and source it before running the install command if you prefer.)*

3. **Run the Application**
   ```bash
   uvicorn main:app --reload
   ```

4. **Experience the Chat**
   Open your browser and navigate to `http://127.0.0.1:8000`

## 🧠 Core Architecture
- **Knowledge Base (`faq_data.json`)**: Contains the list of questions and answers. Feel free to extend this simply by appending new objects!
- **FastAPI Server (`main.py`)**: Loads the Transformer model at startup, preventing latency on individual queries. 
- **Frontend Assets (`static/`)**: Contains the meticulously crafted structure and logic that connects to our Deep Learning backend without external UI frameworks like Tailwind or React.

## 📝 License
This project was built for academic & practical evaluation. Feel free to fork and modify!
