import os
import json
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("models/gemini-3.8-flash")


import streamlit as st

st.set_page_config(page_title="AI Content Generator")

prompt_templates = {
    "Instagram Caption": "Write an engaging Instagram caption about {topic}. Use a {tone} tone. Include relevant hashtags.",

    "Facebook Post": "Write an informative Facebook post about {topic}. Use a {tone} tone.",

    "Blog": "Write a well-structured blog about {topic}. Use a {tone} tone with a heading and introduction.",

    "Email": "Write a professional email about {topic}. Use a {tone} tone."
}

examples = {
    "Instagram Caption": "Learn graphic designing and turn your creativity into amazing designs! #GraphicDesign",

    "Facebook Post": "Join our graphic designing course and improve your creative skills.",

    "Blog": "Graphic designing is a creative skill that helps people communicate through visuals.",

    "Email": "Dear Student, We are pleased to invite you to our graphic designing course."
}

st.title("AI Content Generator")

st.write("Create captions, blogs and emails with AI!")

topic = st.text_input("Enter your topic")

content_type = st.selectbox(
    "Select Content Type",
    ["Instagram Caption", "Facebook Post", "Blog", "Email"]
)

tone = st.selectbox(
    "Select Tone",
    ["Professional", "Friendly", "Creative"]
)

if st.button("Generate Content"):
    if topic:
        prompt = prompt_templates[content_type].format(
            topic=topic,
            tone=tone
        )

        prompt += "\n\nReturn the output in JSON format with these keys: title, content, hashtags. Return only valid JSON."

        example = examples[content_type]

        prompt = prompt + "\n\nHere is an example of the expected writing style:\n" + example

        with st.spinner("Generating content... Please wait"):
            try:
                response = model.generate_content(prompt)

                try:
                    data = json.loads(response.text)

                    st.subheader(data.get("title", "Generated Content"))
                    st.write(data.get("content", ""))

                    hashtags = data.get("hashtags", [])

                    if hashtags:
                        st.markdown("**Hashtags**")
                        if isinstance(hashtags, list):
                            st.write(" ".join(hashtags))
                        else:
                            st.write(hashtags)

                except json.JSONDecodeError:
                    st.subheader("Generated Content")
                    st.write(response.text)

            except Exception as e:
                st.error(f"Error: {e}")
                
    else:
        st.warning("Please enter a topic!")