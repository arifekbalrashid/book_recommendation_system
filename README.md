#  Book Recommender System

A **Book Recommender System** built with Python and Streamlit that allows users to discover books based on their preferences. Users can either get personalized **book recommendations** or explore the **top popular books** based on ratings.

## 🔗 Live Demo
Try the app here: [Streamlit Demo](https://book-recommendation-sys.streamlit.app)

---

##  Features

### 1. Book Recommendations
- Select a book from a dropdown.
- Get **5 similar books** based on user ratings and content similarity.
- See **book covers, titles, and authors**.

### 2. Top 50 Books
- Explore the **top 50 books** sorted by:
  - **Average Rating**
  - **Number of Ratings**
- Includes book covers, titles, authors, and ratings.
- Easily switch sorting with radio buttons.

### 3. Responsive and Clean UI
- Built using **Streamlit**.
- Books are displayed in a **5-column grid** with cover images for a professional look.

---

## ⚙️ Installation & Running Locally

1. **Clone the repo**
```bash
git clone https://github.com/arifekbalrashid/book_recommendation_system.git
cd book_recommendation_system
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate   # macOS/Linux
venv\Scripts\activate      # Windows
```

3. **Install Dependencies and run**
```bash
pip3 install -r requirements.txt
streamlit run app.py
```
