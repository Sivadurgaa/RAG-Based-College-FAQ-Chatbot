
# College FAQ RAG Chatbot

## Project Overview
The College FAQ RAG Chatbot is an AI-powered application that answers college-related questions using information from a predefined FAQ dataset.

It uses Retrieval-Augmented Generation (RAG) to retrieve relevant information and generate accurate, context-based answers.

## Features
- Loads college FAQ data from a CSV file.
- Cleans and preprocesses the dataset.
- Generates text embeddings using Sentence Transformers.
- Uses FAISS for similarity-based document retrieval.
- Uses Groq LLM to generate natural-language answers.
- Provides an interactive chatbot interface using Streamlit.
- Avoids generating answers when the required information is unavailable.

## Technologies Used
- Python
- Pandas
- NumPy
- Sentence Transformers
- FAISS
- Groq API
- Streamlit

## Project Structure

```text
RAG-Chatbot/
├── data/
│   └── college_faq.csv
├── app.py
├── load_data.py
├── rag_pipeline.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate to the project folder:

```bash
cd RAG-Chatbot
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the environment on Windows:

```bash
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Create a `.env` file and add your Groq API key:

```text
GROQ_API_KEY=your_groq_api_key
```

## Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal.

## How It Works

1. FAQ data is loaded from the CSV file.
2. The data is converted into text documents.
3. Sentence Transformers generates embeddings.
4. FAISS stores the embeddings and retrieves relevant documents.
5. The retrieved context is passed to the Groq language model.
6. The chatbot generates an answer based on the available information.

## Expected Output

The chatbot answers questions about admissions, courses, fees, library facilities, examinations, placements, and other college-related information.

If the requested information is unavailable in the dataset, the chatbot informs the user.

## Author
Akula Siva Durga

