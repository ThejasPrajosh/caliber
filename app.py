import streamlit as st
import pandas as pd
from calculations import set_options,final_res

#---initialize---
st.set_page_config(page_title="Caliber", page_icon=":tada:",layout="wide")

if "currentpage" not in st.session_state:
    st.session_state.currentpage = "Home"

#---homepage---
if st.session_state.currentpage == "Home":
    st.title("Caliber")
    st.write("Upload the data:")
    uploaded = st.file_uploader("CSV file:", type=["csv"])
    
    if uploaded is not None:
        df = pd.read_csv(uploaded,index_col='S.No')  
        st.session_state.df = df
        st.dataframe(df)
        col1,col2,col3,col4,col5 = st.columns(5)
        with col5:
            next_bt = st.button("Next",type="primary",width="stretch")
        if next_bt == True:
            st.session_state.currentpage ="Options"
            st.rerun()

#---options-page---
elif st.session_state.currentpage == "Options":
    st.subheader("Select:")
    st.write("Use the slider to select score")
    st.session_state.option_kv = set_options(st.session_state.df)
    for i in st.session_state.option_kv.keys():
        st.session_state.option_kv[i] = st.slider(i,min_value=0,max_value=10)

    col1,col2,col3,col4,col5 = st.columns(5)
    with col5:
        next_bt = st.button("Next",type="primary",width="stretch")
    if next_bt == True:
        st.session_state.currentpage ="Results"
        st.rerun()


#---results---
elif st.session_state.currentpage == "Results":
    result = final_res(st.session_state.df,st.session_state.option_kv)
    st.table(result)
    col1,col2,col3,col4,col5 = st.columns(5)
    with col5:
        next_bt = st.button("Return Home",type="primary",width="stretch")
    if next_bt == True:
        st.session_state.currentpage ="Home"
        st.rerun()
