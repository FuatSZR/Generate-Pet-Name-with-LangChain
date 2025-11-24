import langchain_helper as lh
import streamlit as st

st.title("Pet Name Generator")

animal_type = st.text_input("Enter the type of animal (e.g., dog, cat):",max_chars=10)
pet_color = st.text_input("Enter the color of the pet:",max_chars=15)
if st.button("Generate Pet Names"):
    if animal_type and pet_color:
        pet_names = lh.generate_pet_name(animal_type, pet_color)
        st.subheader("Suggested Pet Names:")
        st.write(pet_names)
    else:
        st.error("Please enter both the animal type and pet color.")
