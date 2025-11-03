import pickle
import streamlit as st
import pandas as pd
import numpy as np
#import plotly.express as px


# Load the trained kmeans model
kmeans=pickle.load(open('kmeans.pickle', 'rb'))

st.title("Customer Segmentation App")
st.write('Enter Customers Details')

# Row 1
col1, col2, col3 = st.columns(3)

with col1:
    st.header('Age')
    age= st.number_input('Age', min_value=18, max_value=100, value=40)
with col2:
    st.header('Spending_Score')
    Spending_Score = st.number_input('Spending_Score', min_value=0.0, max_value=100.0, value=1.0)

with col3:
    st.header('Annual Income (k$)')
    Annual_Income= st.number_input('Annual Income', min_value=0.0, max_value=200.0, value=10.0)

# Create the cluster function
def Clustering(age, Spending_Score, Annual_Income):
    new_customer=np.array([[age, Spending_Score, Annual_Income]])
    predicted_cluster=kmeans.predict(new_customer)

    if predicted_cluster[0]==0:
        return 'Discount'
    elif predicted_cluster[0]==1:
        return 'Bonus'
    elif predicted_cluster[0]==2:
        return 'Promotion'
    else:
        return 'Brand Ambassador'
# Predict Button
if st.button('Predict Cluster'):
    cluster_label = Clustering(age, Spending_Score, Annual_Income)
    st.success(f'The Customer belong to {cluster_label} cluster.')

