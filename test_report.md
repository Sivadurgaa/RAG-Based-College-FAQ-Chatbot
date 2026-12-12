
# RAG-Based College FAQ Chatbot – Test Report

## 1. Overview

This report documents the testing performed on the College FAQ RAG Chatbot.

The chatbot retrieves relevant information from the provided CSV dataset and generates answers using the Groq LLM. It is designed to answer only from the dataset and return a predefined message when information is unavailable.

## 2. Test Cases

| Test No. | Question | Expected Answer | Actual Answer | Result |
|---|---|---|---|---|
| 1 | When do admissions begin? | Admissions begin in June each academic year. | Admissions begin in June each academic year. | Pass |
| 2 | What undergraduate courses are available? | BCA, BBA, BCom, and BSc. | The college offers BCA, BBA, BCom, and BSc undergraduate programs. | Pass |
| 3 | How can students pay their fees? | Through online payment or at the college accounts office. | Students can pay fees through online payment or at the college accounts office. | Pass |
| 4 | How are students evaluated? | Through internal assessments, assignments, and semester examinations. | Students are evaluated through internal assessments, assignments, and semester examinations. | Pass |
| 5 | Is Wi-Fi available on campus? | Wi-Fi access is available for students and faculty. | Yes, Wi-Fi access is available for students and faculty on campus. | Pass |
| 6 | What postgraduate courses are offered? | MCA, MBA, and MSc. | The college offers MCA, MBA, and MSc postgraduate programs. | Pass |
| 7 | What documents are required for admission? | Academic certificates, identity proof, passport-size photographs, and transfer certificate. | Students need academic certificates, identity proof, passport-size photographs, and a transfer certificate. | Pass |
| 8 | What are the library timings? | 9 AM to 5 PM, Monday through Saturday. | The library is open from 9 AM to 5 PM, Monday through Saturday. | Pass |
| 9 | Can students borrow books? | Students can borrow books using a valid college library card. | Yes, students can borrow books using their valid college library card. | Pass |
| 10 | What is the college hostel fee? | The chatbot should return the predefined fallback response because this information is not available in the dataset. | I could not find this information in the provided dataset. | Pass |

## 3. Test Summary

- Total test cases: 10
- Passed: 10
- Failed: 0
- Overall result: 10/10 passed

## 4. Conclusion

The chatbot successfully answered the tested questions using information available in the FAQ dataset. It also correctly returned the predefined fallback response when the requested information was unavailable.

These tests demonstrate the basic retrieval and grounded-answering functionality of the RAG-based chatbot.
