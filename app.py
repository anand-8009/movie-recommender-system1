import streamlit as st
import pickle
import requests

def fetch_poster(movie_id):
    try:
        response = requests.get(
            f'https://api.themoviedb.org/3/movie/{movie_id}?api_key=92ef4771df607c1de129caf9ce1cdfd4&language=en-US'
        )
        response.raise_for_status()
        data = response.json()
        full_path = "https://image.tmdb.org/t/p/w500/" + data['poster_path']
        return full_path
    except Exception as e:
        # Return None or a placeholder image URL if fetching fails
        return None

similarity_scores = pickle.load(open('similarity.pkl', 'rb'))

def recommend_movie(movie):
    movie_index = (new_df[new_df['title'] == movie]).index[0]
    distances = similarity_scores[movie_index]
    recommended_movie = sorted(enumerate(distances), reverse=True, key=lambda x: x[1])[1:6]
    l = []
    movie_poster = []
    for i in recommended_movie:
        l.append(new_df.loc[i[0], 'title'])
        poster_url = fetch_poster(new_df.loc[i[0], 'movie_id'])
        movie_poster.append(poster_url)
    return l, movie_poster

new_df = pickle.load(open('movie.pkl', 'rb'))
movie_list = new_df['title'].values
st.title('Movie Recommender System')
option = st.selectbox("Select movie name for recommendation", movie_list)

if st.button('Recommend movies'):
    recommended_movie_names, recommended_movie_posters = recommend_movie(option)
    col1, col2, col3, col4, col5 = st.columns(5)
    columns = [col1, col2, col3, col4, col5]
    for idx in range(5):
        with columns[idx]:
            st.text(recommended_movie_names[idx])
            if recommended_movie_posters[idx]:
                st.image(recommended_movie_posters[idx])
            else:
                st.write("Poster not available")