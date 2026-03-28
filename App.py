import streamlit as st
import pickle
import pandas as pd
import requests

@st.cache_data
def fetch_poster(movie_id):
    import requests
    import time

    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=b6694e70094e87c67c0f6e7202752af9"

    # try 3 times before failing
    for _ in range(3):
        try:
            data = requests.get(url, timeout=5).json()

            if data.get("poster_path"):
                return "https://image.tmdb.org/t/p/w500/" + data["poster_path"]

        except:
            time.sleep(1)

    # if API fails → always return placeholder
    return "https://via.placeholder.com/300x450?text=No+Poster"
def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]

    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies = []
    recommended_movies_poster = []

    for i in movies_list:
        movie_id = movies.iloc[i[0]].id
        movie_title = movies.iloc[i[0]].title
        

        recommended_movies.append(movie_title)
        recommended_movies_poster.append(fetch_poster(movie_id))

    return recommended_movies, recommended_movies_poster

movies_dict = pickle.load(open("movie_dict.pkl","rb"))
movies = pd.DataFrame(movies_dict)

similarity = pickle.load(open("similarity.pkl",'rb'))

st.title("Movies Recommender System")

selected_movie_name = st.selectbox("Select a movie", movies["title"].values)

if st.button('Recommend'):
    name,poster = recommend(selected_movie_name)
    
    col1,col2,col3,col4,col5 = st.columns(5)
    with col1:
       st.header(name[0])
       st.image(poster[0])
    with col2:
       st.header(name[1])
       st.image(poster[1])
    with col3:
       st.header(name[2])
       st.image(poster[2])
    with col4:
       st.header(name[3])
       st.image(poster[3])
    with col5:
       st.header(name[4])
       st.image(poster[4])

    
        

