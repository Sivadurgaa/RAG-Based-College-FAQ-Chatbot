
import streamlit as st
from rag_pipeline import generate_answer

# Page configuration
st.set_page_config(
    page_title="College FAQ RAG Chatbot",
    page_icon="🎓",
    layout="centered"
)

# Application title
st.title("🎓 College FAQ Chatbot")
st.write("Ask questions about college information.")

st.info(
    "This chatbot answers questions using only the "
    "information available in its FAQ dataset."
)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept user question
user_question = st.chat_input("Ask your college-related question...")

if user_question:

    # Display user question
    st.session_state.messages.append({
        "role": "user",
        "content": user_question
    })

    with st.chat_message("user"):
        st.markdown(user_question)

    # Generate chatbot answer
    with st.chat_message("assistant"):

        with st.spinner("Searching the dataset and generating answer..."):
            try:
                answer = generate_answer(user_question)
                st.markdown(answer)

            except Exception as e:
                answer = "Sorry, something went wrong. Please try again."
                st.error(f"{answer}\n\nError: {e}")

    # Save assistant response
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

# Clear conversation button
if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()
