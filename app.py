import pickle
import streamlit as st
import requests

def recommend(movie):
    index=movies[movies['title']==movie].index[0]
    distances=sorted(list(enumerate(similarity[index])),reverse=True,key=lambda x:x[1])
    recommened_movies_name=[]
    recommended_movies_poster=[]
    for i in distances[1:6]:
        movie_id=movies.iloc[i[0]]['movie_id']
        recommened_movies_name.append(movies.iloc[i[0]]['title'])
    return recommened_movies_name,recommended_movies_poster   
      


st.header("Movies Recommendation System Using Machine Learning")
movies=pickle.load(open('artifacts/movie_list.pkl','rb'))
similarity=pickle.load(open('artifacts/similarity.pkl','rb'))
movie_list=movies['title'].values
selected_movie=st.selectbox(
    'Type or select a movie to get recommendation',
    movie_list
)
if st.button('Show Recommendation'):
    recommened_movies_name,recommended_movies_poster=recommend(selected_movie)
    col1,col2,col3,col4,col5=st.columns(5)
    with col1:
        st.text(recommened_movies_name[0])

    with col2:
        st.text(recommened_movies_name[1])
    
    with col3:
        st.text(recommened_movies_name[2])
    
    with col4:
        st.text(recommened_movies_name[3])

    with col5:
        st.text(recommened_movies_name[4])