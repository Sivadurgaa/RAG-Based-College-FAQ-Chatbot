# College FAQ RAG Chatbot

## 1. Project Overview

The **College FAQ RAG Chatbot** is an AI-powered application that answers college-related questions using information available in a predefined FAQ dataset.

The application uses **Retrieval-Augmented Generation (RAG)** to retrieve relevant information from the dataset and generate natural-language answers using a Large Language Model (LLM).

It uses Sentence Transformers to generate text embeddings, FAISS for similarity-based document retrieval, Groq API for answer generation, and Streamlit to provide an interactive chatbot interface.

The chatbot is designed to answer questions based only on the retrieved dataset information. If the requested information is unavailable, it returns a predefined fallback response:

"I could not find this information in the provided dataset."

## 2. Features

- Loads college FAQ information from a CSV dataset.
- Cleans and preprocesses the dataset using Pandas.
- Converts FAQ records into searchable text documents.
- Generates text embeddings using Sentence Transformers.
- Uses FAISS for similarity-based document retrieval.
- Integrates Groq LLM for natural-language answer generation.
- Uses retrieved context to generate dataset-grounded answers.
- Returns a predefined response when information is unavailable.
- Provides an interactive chatbot interface using Streamlit.
- Maintains conversation history during the session.
- Includes a Clear Chat option to reset the conversation.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Dataset loading and preprocessing |
| NumPy | Numerical operations and embedding handling |
| Sentence Transformers | Text embedding generation |
| FAISS | Similarity-based vector search |
| Groq API | Large Language Model integration |
| Streamlit | Interactive chatbot interface |
| python-dotenv | Environment variable management |

## 4. Project Structure

```text
RAG-Based-College-FAQ-Chatbot/
│
├── data/
│   └── college_faq.csv
│
├── screenshots/
│   ├── 01_chatbot_tests_1_2.png
│   ├── 02_chatbot_tests_3_5.png
│   ├── 03_admission_and_courses.png
│   └── 04_fees_evaluation_wifi.png
│
├── app.py
├── load_data.py
├── rag_pipeline.py
├── requirements.txt
├── test_report.md
├── .gitignore
└── README.md
```

**Note:** The `.env` file is created locally to store the Groq API key. It is excluded from GitHub to protect sensitive information. The virtual environment folder is also excluded.

## 5. Installation and Setup

### Prerequisites

- Python 3.10 or above
- Git
- Visual Studio Code (recommended)
- Groq API key

### Step 1: Clone the Repository

```bash
git clone https://github.com/Sivadurgaa/RAG-Based-College-FAQ-Chatbot.git
```

### Step 2: Navigate to the Project Folder

```bash
cd RAG-Based-College-FAQ-Chatbot
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Configure the Groq API Key

Create a file named `.env` in the project root directory.

Add your Groq API key:

```text
GROQ_API_KEY=your_groq_api_key
```

Do not upload your actual API key to GitHub.

## 6. Run the Application

Start the Streamlit application using:

```bash
streamlit run app.py
```

After the application starts, open the local URL displayed in the terminal, usually:

```text
http://localhost:8501
```

The College FAQ Chatbot interface will appear in your browser.

## 7. How It Works

The chatbot follows a Retrieval-Augmented Generation workflow.

1. **Dataset Loading:** College FAQ records are loaded from the CSV file using Pandas.
2. **Data Preprocessing:** Duplicate records and records with missing questions or answers are removed.
3. **Document Preparation:** FAQ categories, questions, and answers are combined into searchable text documents.
4. **Embedding Generation:** Sentence Transformers converts the text documents into numerical vector embeddings.
5. **Vector Indexing:** FAISS stores the embeddings and enables efficient similarity-based retrieval.
6. **Question Retrieval:** When a user asks a question, the system generates its embedding and retrieves the most relevant FAQ documents.
7. **Answer Generation:** The retrieved context and user question are passed to the Groq language model with instructions to answer only from the provided context.
8. **Grounded Response:** The chatbot displays the generated answer. If relevant information is unavailable, it returns the predefined fallback response.

## 8. Expected Output

The chatbot provides an interactive interface where users can ask questions related to the available college FAQ information.

Example questions include:

- What postgraduate courses are offered?
- What documents are required for admission?
- What are the library timings?
- Can students borrow books?
- What is the college hostel fee?

When the information is available, the chatbot generates an answer using the retrieved dataset context.

When the requested information is unavailable, it returns:

"I could not find this information in the provided dataset."

## 9. Testing

The chatbot was tested with 10 questions covering different college FAQ topics, including admissions, courses, library facilities, fees, and examinations.

**Test Summary:**

- Total test cases: 10
- Passed: 10
- Failed: 0
- Overall result: 10/10 passed

Detailed test cases, expected results, actual responses, and test conclusions are documented in [test_report.md](test_report.md).

Screenshots of the chatbot testing are available in the [screenshots](screenshots/) folder.

## 10. Screenshots

The screenshots demonstrate the chatbot interface and its responses to the tested questions.

- [Chatbot Tests 1 and 2](screenshots/01_chatbot_tests_1_2.png)
- [Chatbot Tests 3 to 5](screenshots/02_chatbot_tests_3_5.png)
- [Admissions and Courses](screenshots/03_admission_and_courses.png)
- [Fees, Evaluation and Wi-Fi](screenshots/04_fees_evaluation_wifi.png)

## 11. Limitations

- The chatbot can answer only questions supported by the available FAQ dataset.
- The quality of answers depends on the dataset content and retrieval results.
- An active internet connection and valid Groq API key are required for LLM-based answer generation.
- The current application uses a predefined college FAQ CSV dataset.

## 12. Future Enhancements

- Allow users to upload their own CSV or JSON datasets.
- Support additional document formats such as PDF.
- Display retrieved source records with chatbot answers.
- Display similarity scores for retrieved documents.
- Improve retrieval accuracy with larger datasets.
- Add more evaluation metrics and testing options.

## 13. Author

**Akula Siva Durga**

## 14. GitHub Repository

 [RAG-Based-College-FAQ-Chatbot](https://github.com/Sivadurgaa/RAG-Based-College-FAQ-Chatbot)
 