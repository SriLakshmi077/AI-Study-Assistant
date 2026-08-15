import streamlit as st
from google.genai import genai

# -------------------------
# PAGE SETTINGS
# -------------------------

st.set_page_config(
    page_title="AI Study Assistant",
    page_icon="📚",
    layout="wide"
)

# -------------------------
# GEMINI AI CONNECTION
# -------------------------

client = genai.Client(
    api_key=st.secrets["GEMINI_API_KEY"]
)

# -------------------------
# TITLE
# -------------------------

st.title("📚 AI Study Assistant")

st.write(
    "Welcome! Your AI-powered study assistant is ready."
)

# -------------------------
# TOPIC INPUT
# -------------------------

st.subheader("📝 Enter your study topic")

topic = st.text_input(
    "What do you want to study?",
    placeholder="Example: Dijkstra Algorithm"
)

# -------------------------
# STUDY BUTTON
# -------------------------

if st.button("📖 Study"):

    if topic.strip() == "":
        st.warning("⚠️ Please enter a topic first.")

    else:

        topic = topic.strip()

        # -------------------------
        # AI PROMPT
        # -------------------------

        prompt = f"""
You are an AI Study Assistant for a college student.

The student wants to study this topic:

{topic}

Create easy-to-understand study material.

Include:

1. Study Plan
2. Quick Explanation
3. Important Points
4. Working / Steps
5. Simple Example
6. Practice Questions
7. Short Notes

Explain everything in simple English.
Use headings and bullet points.
Keep the explanation useful for exam preparation.
"""

        # -------------------------
        # GEMINI RESPONSE
        # -------------------------

        with st.spinner("🤖 Gemini AI is preparing your study material..."):

            try:

                response = client.models.generate_content(
                    model="gemini-3.6-flash",
                    contents=prompt
                )

                ai_text = response.text

                st.success(
                    f"✅ AI study material generated for: {topic}"
                )

                # -------------------------
                # DISPLAY AI MATERIAL
                # -------------------------

                st.write("## 🤖 AI Generated Study Material")

                st.markdown(ai_text)

                # -------------------------
                # QUIZ
                # -------------------------

                st.write("## 🧠 Quick Quiz")

                quiz_prompt = f"""
Create one multiple-choice question about:

{topic}

Give:
- Question
- 4 options
- Correct answer

Keep it easy for a college student.
"""

                quiz_response = client.models.generate_content(
                    model="gemini-3.6-flash",
                    contents=quiz_prompt
                )

                st.markdown(quiz_response.text)

                # -------------------------
                # PROGRESS
                # -------------------------

                st.write("## 📊 Study Progress")

                st.progress(100)

                st.write("✅ AI Study Plan")
                st.write("✅ AI Explanation")
                st.write("✅ Important Points")
                st.write("✅ Working / Steps")
                st.write("✅ Example")
                st.write("✅ Practice Questions")
                st.write("✅ AI Quiz")

            except Exception as e:

                st.error(
                    "❌ Something went wrong while connecting to Gemini."
                )

                st.write(
                    "Please check your API key and internet connection."
                )

else:

    st.info(
        "👆 Enter a study topic above and click Study."
    )