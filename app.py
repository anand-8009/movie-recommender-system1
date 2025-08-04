import streamlit as st
import pickle
import requests
def fetch_poster(movie_id):
   response=requests.get('https://api.themoviedb.org/3/movie/{}?api_key=92ef4771df607c1de129caf9ce1cdfd4&language=en-US'.format(movie_id))
   data = response.json()
   
   full_path = "https://image.tmdb.org/t/p/w500/" + data['poster_path']
   return full_path
similarity_scores=pickle.load(open('similarity.pkl','rb'))
def recommend_movie(movie):
  movie_index=(new_df[new_df['title']==movie]).index[0]
  distances=similarity_scores[movie_index]
  recommended_movie=sorted(enumerate(distances),reverse=True,key=lambda x:x[1])[1:6]
  l=[]
  movie_poster=[]
  for i in recommended_movie:
      l.append(new_df.loc[i[0],'title'])
      movie_poster.append(fetch_poster(new_df.loc[i[0],'movie_id']))
  return l,movie_poster
new_df=pickle.load(open('movie.pkl','rb'))
movie_list=new_df['title'].values
st.title('Movie Recommender System')
option=st.selectbox("Select movie name for recommendation",movie_list)
if st.button('Recommend movies'):
  recommended_movie_names,recommended_movie_posters = recommend_movie(option)
  for i in recommended_movie_names:
       st.write(i)
  col1, col2, col3,col4,col5 = st.columns(5)
  with col1:
        st.text(recommended_movie_names[0])
        st.image(recommended_movie_posters[0])
  with col2:
        st.text(recommended_movie_names[1])
        st.image(recommended_movie_posters[1])

  with col3:
        st.text(recommended_movie_names[2])
        st.image(recommended_movie_posters[2])
  
  with col4:
        st.text(recommended_movie_names[3])
        st.image(recommended_movie_posters[3])
  with col5:
        st.text(recommended_movie_names[4])
        st.image(recommended_movie_posters[4])