# AI-Powered Study Notes Summarizer and Quiz Generator Using Generative AI

## 📌 Project Overview

The **AI-Powered Study Notes Summarizer and Quiz Generator** is a Generative AI-based application designed to help students learn more effectively. It uses Google's Gemini API to summarize study materials, extract important keywords, and generate multiple-choice questions (MCQs) from uploaded PDF documents or manually entered text.

The application also includes an evaluation module to measure summary quality and keyword extraction performance using standard evaluation metrics.

## 🎯 Objectives

- Automatically summarize lengthy study materials.
- Extract important keywords from educational content.
- Generate multiple-choice questions with answers and explanations.
- Allow students to attempt quizzes and view their scores.
- Evaluate generated summaries and extracted keywords using evaluation metrics.
- Provide a simple and interactive interface for students.

## ✨ Key Features

### 1. PDF Text Extraction
- Upload study materials in PDF format.
- Extract text from uploaded PDF documents.
- Display the extracted content for further processing.

### 2. AI-Based Text Summarization
- Generate concise summaries from study materials.
- Use Google Gemini to understand and summarize the content.
- Download generated summaries.

### 3. Keyword Extraction
- Identify important keywords from the given text.
- Display the extracted keywords.
- Download the keyword results.

### 4. AI-Based Quiz Generation
- Automatically generate five multiple-choice questions.
- Provide four options for each question.
- Display correct answers and explanations.
- Allow students to attempt the quiz and calculate their scores.

### 5. Model Evaluation
The project evaluates generated outputs using the following metrics:

**Summary Evaluation**
- ROUGE-1
- ROUGE-2
- ROUGE-L

**Keyword Evaluation**
- Precision
- Recall
- F1-Score

**Quiz Evaluation**
- Quiz Accuracy (learner's score against the generated answer key).

### 6. Evaluation Dashboard
- Display evaluation results in tabular format.
- Generate graphs for comparing ROUGE scores.
- Visualize keyword extraction performance.
- Display individual evaluation results.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Web application interface |
| Google Gemini API | Generative AI functionalities |
| Pandas | Dataset handling and processing |
| PyPDF | PDF text extraction |
| ROUGE Score | Summary evaluation |
| Matplotlib | Graph generation |
| Hugging Face Datasets | Dataset collection |

## 📂 Project Structure

```text
GenAI_Study_Assistant/
│
├── dataset/
│   ├── sciq_dataset.csv
│   └── evaluation_dataset.csv
│
├── results/
│   ├── evaluation_results.csv
│   ├── average_metrics.csv
│   └── graphs/
│       ├── rouge_comparison.png
│       ├── keyword_performance.png
│       └── individual_rouge_performance.png
│
├── app.py
├── ai_service.py
├── pdf_utils.py
├── evaluation.py
├── prepare_dataset.py
├── prepare_sciq_dataset.py
├── prepare_evaluation_data.py
├── run_evaluation.py
├── generate_graphs.py
├── inspect_dataset.py
├── clean_dataset.py
├── test_gemini.py
├── test_pdf.py
├── test_quiz.py
├── test_evaluation.py
├── requirements.txt
├── .env
└── .gitignore
```

## 📊 Dataset Information

The project uses the **SciQ dataset** from Allen Institute for AI, available through Hugging Face.

- Dataset: SciQ
- Dataset source: Allen Institute for AI
- Original training dataset: 11,679 records
- Selected records: 150
- Evaluation records: 10
- Data format: CSV

The evaluation dataset contains study passages with manually prepared reference summaries and expected keywords.

The SciQ dataset is licensed under CC BY-NC 3.0. Please refer to its license and usage conditions.

## 📈 Evaluation Results

The system was evaluated using 10 annotated study passages.

| Evaluation Metric | Average Score |
|---|---:|
| ROUGE-1 | 0.3956 |
| ROUGE-2 | 0.1790 |
| ROUGE-L | 0.3224 |
| Precision | 0.4600 |
| Recall | 0.5773 |
| F1-Score | 0.5076 |

**Note:** These are preliminary results based on a small evaluation dataset. ROUGE scores compare generated summaries with reference summaries. Keyword Precision, Recall, and F1-score compare extracted keywords with manually prepared expected keywords. Quiz accuracy measures the learner's performance in the generated quiz.

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/Vaishnavi-g-m-coder/AI_Powered_Study_Assistant.git
```

### Step 2: Navigate to the Project Folder

```bash
cd AI_Powered_Study_Assistant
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

### Step 6: Configure the Gemini API Key

Create a `.env` file in the project root directory and add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Replace the placeholder with your own API key. Never upload your `.env` file or share your API key publicly.

### Step 7: Run the Application

```bash
streamlit run app.py
```

The application will open in your default web browser.

## 🚀 How to Use

1. Open the application.
2. Upload a PDF document or enter study material manually.
3. Generate a summary using the AI summarization feature.
4. Extract important keywords from the content.
5. Generate a multiple-choice quiz.
6. Attempt the quiz and submit your answers.
7. View your quiz score and explanations.
8. Explore the evaluation dashboard and performance graphs.

## 🔮 Future Enhancements

- Support for multiple languages.
- OCR support for scanned PDF documents.
- Difficulty-based quiz generation.
- More advanced evaluation of generated questions.
- Student progress tracking.
- Personalized learning recommendations.
- Support for additional document formats.

## 👩‍💻 Developed By

**Vaishnavi G M**

Master of Computer Applications (MCA)

Vidyavardhaka College of Engineering (VVCE), Mysuru

## 📚 References

- Google Gemini API documentation.
- Streamlit documentation.
- Hugging Face SciQ dataset.
- ROUGE evaluation metric.
- Python documentation.
