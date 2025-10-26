import streamlit as st
import pickle
import numpy as np
import pandas as pd

# Load Data
popular_df = pickle.load(open('popular.pkl', 'rb'))  # has Book-Title, num_rating, avg_rating, and Image-URL-M
pt = pickle.load(open('pt.pkl', 'rb'))  # pivot table
books = pickle.load(open('books.pkl', 'rb'))  # book details
similarity_scores = pickle.load(open('similarity_scores.pkl', 'rb'))  # similarity matrix

# Page Config
st.set_page_config(page_title="Book Recommender System", layout="wide")
st.title("Book Recommender System")
st.caption("Find similar books or explore the most popular ones!")

# Tabs
tab1, tab2 = st.tabs(["Get Book Recommendations", "Top 50 Books"])

# Function: Recommend
def recommend(book_name):
    index = np.where(pt.index == book_name)[0][0]
    similar_items = sorted(list(enumerate(similarity_scores[index])),
                           key=lambda x: x[1], reverse=True)[1:6]
    
    data = []
    for i in similar_items:
        item = []
        temp_df = books[books['Book-Title'] == pt.index[i[0]]]
        item.extend(list(temp_df.drop_duplicates('Book-Title')['Book-Title'].values))
        item.extend(list(temp_df.drop_duplicates('Book-Title')['Book-Author'].values))
        item.extend(list(temp_df.drop_duplicates('Book-Title')['Image-URL-M'].values))
        data.append(item)
    
    return data


# TAB 1: Recommendations
with tab1:
    st.subheader("Find Similar Books")

    book_list = pt.index.values
    selected_book = st.selectbox("Select a Book:", book_list)

    if st.button("Recommend"):
        recommendations = recommend(selected_book)
        st.write("Recommended Books:")
        
        cols = st.columns(5)
        for i, col in enumerate(cols):
            if i < len(recommendations):
                with col:
                    st.image(recommendations[i][2], use_container_width=True)
                    st.write(f"**{recommendations[i][0]}**")
                    st.caption(f"by {recommendations[i][1]}")


# TAB 2: Top 50 Books
with tab2:
    st.subheader("Top 50 Books")

    sort_option = st.radio(
        "Sort By:",
        ("Average Rating", "Number of Ratings"),
        horizontal=True
    )

    if sort_option == "Average Rating":
        top_books = popular_df.sort_values("avg_rating", ascending=False).head(50)
    else:
        top_books = popular_df.sort_values("num_rating", ascending=False).head(50)

    st.write(f"### Showing Top 50 Books by **{sort_option}**")

    # Check if image column exists
    image_col = None
    for col in ['Image-URL-M', 'Image-URL-L', 'Image-URL-S']:
        if col in top_books.columns:
            image_col = col
            break

    for i in range(0, 50, 5):
        cols = st.columns(5)
        for j, col in enumerate(cols):
            if i + j < len(top_books):
                book = top_books.iloc[i + j]
                with col:
                    if image_col and pd.notna(book[image_col]):
                        st.image(book[image_col], use_container_width=True)
                    st.write(f"{book['Book-Title']}")
                    if 'Book-Author' in book:
                        st.caption(f"by {book['Book-Author']}")
                    st.caption(f"{round(book['avg_rating'],2)} | {book['num_rating']} ratings")
