import streamlit as st
st.title("My Portfolio")
#st.image("profile.png", width = 180)
st.write("welcome to my personal portfolio")

# about
st.header("About Me")
st. write("Hello!  Iam Sristi Singh")
st.write("B-Tech in CSE(DS)")

#skills
st.header("Skills")

st.markdown("""
            -Python
            -SQL
            -HTML
            -CSS
            -Streamlit
            -AI web devlopment""")

#project

st.header("Projects")

st.write("🎵 Music Teacher Personal Information Website")
st.write("- Designed a website to display teacher information, courses, and contact details.")

st.write("🏠 House Price Prediction")
st.write("- Machine Learning project to predict house prices using Python.")

st.write("💳 Loan Defaulter Prediction")
st.write("- Data Science project to predict loan default using classification algorithms.")

#Excperience
st.header("Experience")

st.write("Fresher")
st.write("Worked on academic and personal projects.")

st.header("Contact")

st.write("Email: sristisingh@gmail.com")
st.write("GitHub: github.com/username")
st.write("LinkedIn: linkedin.com/in/username")