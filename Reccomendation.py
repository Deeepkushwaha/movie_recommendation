import streamlit as st
import joblib
import requests

df=joblib.load('dataset/df.pkl')
vectors=joblib.load('dataset/vectors.pkl')
model=joblib.load('dataset/model.pkl')


st.title("Movie Reccomendation System")

item=st.selectbox(label='Select a Movie',options=df.name)

st.header("Here are Top 5 Movie reccomendations")
if st.button("Reccomend"):
    index=df[df.name==item].index[0]
    test_vector=vectors[index]
    scores,indexes=model.kneighbors([test_vector],n_neighbors=6)
    rows=df.iloc[indexes[0][1:]]
    cols=st.columns(5)
    i=0
    for n,mid in zip(rows.name.values,rows.movie_id.values):
        url=f"http://www.omdbapi.com/?i={mid}&apikey=48972038"
        resp=requests.get(url)
        purl=resp.json()['Poster']
        with cols[i]:
            st.text(n)
            if purl!='N/A' or purl=='' or purl==None:
                st.image(purl)
            else:
                st.image('dataset/default_poster.jpg')
        i+=1