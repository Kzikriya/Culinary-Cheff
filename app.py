import streamlit as st
import google.generativeai as genai

# App UI
st.set_page_config(page_title="Culinary Chef", page_icon="👨‍🍳", layout="wide")
st.title("👨‍🍳 Culinary Chef - AI Recipe Generator")
st.markdown("Create delicious recipes from ingredients you have")

# API key input
api_key = st.sidebar.text_input("Enter your Gemini API Key:", type="password")
if not api_key:
    st.info("👈 Please enter your Gemini API key in the sidebar to continue")
    st.stop()

# Configure Gemini
try:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-pro')
except Exception as e:
    st.error("Invalid API key. Please check your API key and try again.")
    st.stop()

# Layout
col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("Your Ingredients")
    ingredients = st.text_area(
        "What ingredients do you have?",
        placeholder="Enter ingredients separated by commas (e.g., chicken, rice, tomatoes, garlic)",
        height=150
    )
    
    st.subheader("Meal Preferences")
    diet_type = st.selectbox(
        "Dietary Preference",
        ["Any", "Vegetarian", "Vegan", "Gluten-Free", "Keto", "Paleo"]
    )
    
    cuisine = st.multiselect(
        "Cuisine Style (optional)",
        ["Italian", "Mexican", "Chinese", "Indian", "Mediterranean", "American", "Thai", "Japanese"]
    )
    
    cooking_time = st.slider("Max Cooking Time (minutes)", 10, 120, 30)
    
    st.subheader("Special Instructions")
    restrictions = st.text_input("Allergies or restrictions (optional):")
    
    generate_recipe = st.button("Generate Recipe 🍳", type="primary")

with col2:
    st.subheader("Your Custom Recipe")
    
    if generate_recipe:
        if ingredients:
            with st.spinner("Creating your custom recipe..."):
                # Build prompt
                cuisine_text = f"{', '.join(cuisine)} " if cuisine else ""
                prompt = f"""
                Create a {diet_type.lower()} {cuisine_text}recipe using these ingredients: {ingredients}.
                Maximum cooking time: {cooking_time} minutes.
                Dietary restrictions: {restrictions if restrictions else 'None'}.
                
                Provide a detailed recipe with:
                1. Creative recipe name
                2. Preparation time and cooking time
                3. Complete ingredients list with quantities
                4. Step-by-step instructions
                5. Serving suggestions
                
                Make the recipe appealing and easy to follow.
                """
                
                try:
                    response = model.generate_content(prompt)
                    st.success("Here's your custom recipe!")
                    st.markdown(response.text)
                    
                    # Download option
                    st.download_button(
                        label="Save Recipe",
                        data=response.text,
                        file_name="custom_recipe.txt",
                        mime="text/plain"
                    )
                except Exception as e:
                    st.error("Failed to generate recipe. Please try again.")
        else:
            st.warning("Please enter at least some ingredients")
    
    # Recipe of the day
    st.subheader("Recipe of the Day")
    st.info("""
    **Creamy Mushroom Pasta**
    *Ready in 25 minutes • Vegetarian*
    
    A quick and delicious pasta dish with a creamy mushroom sauce.
    """)
    if st.button("Get This Recipe", key="featured_recipe"):
        with st.spinner("Getting the featured recipe..."):
            prompt = """
            Provide a detailed recipe for Creamy Mushroom Pasta that serves 2 people and takes about 25 minutes to make.
            Include ingredients with quantities and step-by-step instructions.
            """
            try:
                response = model.generate_content(prompt)
                st.markdown(response.text)
            except:
                st.error("Could not generate the featured recipe.")

# Footer
st.markdown("---")
st.caption("Powered by Google Gemini • Culinary Chef © 2023")