import streamlit as st

st.set_page_config(
    page_title="AI Study Assistant",
    page_icon="📚"
)

st.title("📚 AI Study Assistant")
st.write("Welcome! Your AI study assistant is ready.")

st.subheader("📝 Enter your study topic")

topic = st.text_input(
    "What do you want to study?",
    placeholder="Example: Dijkstra Algorithm"
)

if st.button("📖 Study"):

    if topic.strip() == "":
        st.warning("⚠️ Please enter a topic first.")

    else:

        topic = topic.strip()

        st.success(f"Study material generated for: {topic}")

        # -------------------------
        # STUDY PLAN
        # -------------------------
        st.write("## 📚 Study Plan")

        st.write("1. Understand the basic concept")
        st.write("2. Learn important points")
        st.write("3. Understand the working step by step")
        st.write("4. Study a simple example")
        st.write("5. Practice questions")
        st.write("6. Take the quiz")

        # -------------------------
        # TOPIC BASED EXPLANATION
        # -------------------------
        st.write("## 💡 Quick Explanation")

        topic_lower = topic.lower()

        if "dijkstra" in topic_lower:

            st.info(
                "Dijkstra's Algorithm is a greedy algorithm "
                "used to find the shortest path from a source "
                "vertex to all other vertices in a weighted graph."
            )

            st.write("### 📌 Important Points")
            st.write("• It uses a greedy approach.")
            st.write("• It finds shortest paths.")
            st.write("• It works with non-negative edge weights.")
            st.write("• Priority Queue can be used for efficient implementation.")

        elif "merge sort" in topic_lower:

            st.info(
                "Merge Sort is a divide-and-conquer sorting algorithm. "
                "It divides the array into smaller parts, sorts them, "
                "and merges them together."
            )

            st.write("### 📌 Important Points")
            st.write("• Uses divide and conquer.")
            st.write("• Time complexity: O(n log n)")
            st.write("• Stable sorting algorithm.")
            st.write("• Requires extra space.")

        elif "binary search" in topic_lower:

            st.info(
                "Binary Search is an efficient searching algorithm "
                "that works on a sorted array by repeatedly dividing "
                "the search space into half."
            )

            st.write("### 📌 Important Points")
            st.write("• Array must be sorted.")
            st.write("• Time complexity: O(log n)")
            st.write("• Repeatedly divides the search space.")

        elif "python" in topic_lower:

            st.info(
                "Python is a high-level, interpreted programming "
                "language known for simple syntax and readability."
            )

            st.write("### 📌 Important Points")
            st.write("• Easy to learn.")
            st.write("• Supports object-oriented programming.")
            st.write("• Widely used in AI and Machine Learning.")
            st.write("• Large number of libraries.")

        else:

            st.info(
                f"{topic} is an important topic. "
                "Start with the basic concept, learn the key points, "
                "understand the working, and practice examples."
            )

        # -------------------------
        # PRACTICE QUESTIONS
        # -------------------------
        st.write("## ❓ Practice Questions")

        st.write(f"1. What is {topic}?")
        st.write(f"2. Explain the main idea of {topic}.")
        st.write(f"3. Give one example of {topic}.")

        # -------------------------
        # SHORT NOTES
        # -------------------------
        st.write("## 📝 Short Notes")

        st.info(
            f"Study Tip: First understand {topic}, "
            "then learn the important points and practice questions."
        )

        # -------------------------
        # QUICK QUIZ
        # -------------------------
        st.write("## 💬 Quick Quiz")

        with st.form("quiz_form"):

            answer = st.radio(
                f"Which step should you do first when learning {topic}?",
                [
                    "Practice difficult questions",
                    "Understand the basic concept",
                    "Skip the examples",
                    "Memorize everything"
                ],
                index=None
            )

            submit_quiz = st.form_submit_button("Submit Quiz")

        if submit_quiz:

            if answer is None:

                st.warning("⚠️ Please select an answer first.")

            elif answer == "Understand the basic concept":

                st.success("✅ Correct! Great job!")

            else:

                st.error(
                    "❌ Try again! First understand the basic concept."
                )

        # -------------------------
        # STUDY PROGRESS
        # -------------------------
        st.write("## 📊 Study Progress")

        st.progress(90)

        st.write("✅ Study Plan")
        st.write("✅ Quick Explanation")
        st.write("✅ Key Points")
        st.write("✅ Practice Questions")
        st.write("✅ Quiz Practice")

else:

    st.info(
        "👆 Enter a study topic above and click Study."
    )