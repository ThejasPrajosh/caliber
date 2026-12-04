import streamlit as st
import pandas as pd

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
            st.write("Hello")
            st.session_state.currentpage ="Options"
            st.rerun()

#---options-page---
elif st.session_state.currentpage == "Options":
    st.subheader("Pick ur options")


#---results---
elif st.session_state.currentpage == "Results":
    st.subheader("Result")



with st.sidebar:
    st.title("Caliber")
    st.divider()
    add_radio = st.radio("Sidebar Options",("Home","Options","Result"),label_visibility="hidden")
