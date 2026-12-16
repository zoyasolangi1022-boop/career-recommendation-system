
import streamlit as st

st.set_page_config(
    page_title="Career Recommendation System",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 AI-Based Career Recommendation System")
st.write("Discover careers that match your interests and skills.")

st.header("Student Information")

name = st.text_input("Enter your name")
age = st.number_input("Enter your age", min_value=13, max_value=100, value=18)

qualification = st.selectbox(
    "Select your qualification",
    ["Matric", "Intermediate", "Bachelor", "Master"]
)

subject = st.selectbox(
    "Your favorite subject",
    ["Computer Science", "Mathematics", "Biology", "English", "Arts", "Business"]
)

interest = st.selectbox(
    "Your career interest",
    ["Technology", "Healthcare", "Business", "Arts", "Teaching"]
)

skills = st.multiselect(
    "Select your skills",
    ["Programming", "Problem Solving", "Communication",
     "Creativity", "Mathematics", "Designing"]
)

if st.button("Recommend Careers"):
    if not name:
        st.warning("Please enter your name.")
    else:
        st.success(f"Welcome {name}!")

        recommendations = {
            "Technology": ["Software Engineer", "AI Engineer", "Web Developer"],
            "Healthcare": ["Doctor"],
            "Business": ["Accountant", "Digital Marketer"],
            "Arts": ["Graphic Designer"],
            "Teaching": ["Teacher"]
        }

        st.subheader("Your Career Recommendations")

        for career in recommendations[interest]:
            st.write("🎯", career)

        st.write("Your selected skills:", ", ".join(skills))
