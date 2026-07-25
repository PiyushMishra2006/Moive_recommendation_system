import streamlit as st
from main import recommend,create_objects

movies_df,similarity = create_objects()
st.title("Movie Recommendation System")
selected_movie_name = st.selectbox("Select Movie to recommend",movies_df['title'])
if st.button("Recommend"):
    movies_title,posters = recommend(selected_movie_name,movies_df,similarity)
    cols = st.columns(5)
    for i in range(5):
        with cols[i]:
            if posters[i] is not None:
                st.image(posters[i])
            else:
                st.write("No poster available")
            st.write(movies_title[i])

