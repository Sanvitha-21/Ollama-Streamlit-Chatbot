import streamlit as st
import ollama

st.title("🤖 My AI Chatbot")

prompt = st.text_input("Enter your question:")

if st.button("Ask AI"):
    if prompt:
        response = ollama.chat(
            model="llama3.2",
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        st.write("### AI Response:")
        st.write(response["message"]["content"])
    else:
        st.warning("Please enter a question.")