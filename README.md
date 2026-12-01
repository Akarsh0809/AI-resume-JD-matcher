
# AI Resume & Job Description Matcher

[![Python CI](https://github.com/Akarsh0809/AI-resume-JD-matcher/actions/workflows/ci.yml/badge.svg)](https://github.com/Akarsh0809/AI-resume-JD-matcher/actions/workflows/ci.yml)


[![Live Demo](https://img.shields.io/badge/Live_Demo-Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://akarsh-ai-resume-matcher.streamlit.app/)



A Python-based application that compares a resume with a job 
description, identifies matching skills and highlights potential 
skill gaps using AI and semantic search.

## Why I Built This Project

I wanted to build a tool that goes beyond traditional keyword-based
resume matching.

While working on the initial version, I noticed that exact keyword
matching missed relevant skills when the same concept was expressed
differently. For example, "reranking" and "re-ranking" were treated
as different skills.

I also experimented with spaCy for skill extraction, but it picked
up unrelated information such as salary, benefits and company names.

To address these problems, I integrated Gemini for contextual 
requirement extraction and Sentence Transformers for retrieving
relevant evidence directly from the resume.

## What the Application Does

- Extracts text from PDF resumes.
- Identifies relevant skills from job descriptions.
- Separates required and preferred skills.
- Finds supporting evidence using keyword and semantic search.
- Classifies skills as matched, partially matched or not found.
- Validates AI-generated evidence against retrieved resume text.
- Calculates text similarity and weighted skill coverage.
- Displays results through an interactive Streamlit dashboard.

The application does not rely on a predefined list of technical
skills, making it adaptable to different roles and industries.


## Application Screenshots

### Home Page
![Home Page](screenshots/homepage.png)

### Resume and Job Description Input
![Document Input](screenshots/Hompage-2.png)

### Analysis Results
![Analysis Results](screenshots/analysis-results.png)


## Tech Stack

| Technology | Why I Used It |
|---|---|
| Python | Core application logic |
| Gemini Flash-Lite | Understand and evaluate job requirements |
| Sentence Transformers | Find semantically relevant resume evidence |
| Scikit-learn | Calculate TF-IDF and cosine similarity |
| PyMuPDF | Extract text from PDF resumes |
| Pydantic | Define structured AI response formats |
| Streamlit | Build a simple interactive user interface |
| Pytest | Test individual components and pipeline behavior |

## How It Works

```mermaid
flowchart TD
    A[Upload Resume PDF] --> B[Extract Resume Text]
    C[Enter Job Description] --> D[Extract Job Requirements]
    B --> E[Hybrid Evidence Retrieval]
    D --> E
    E --> F[Gemini Evaluation]
    F --> G[Validate Evidence]
    G --> H[Calculate Skill Coverage]
    H --> I[Display Results]
    B --> J[TF-IDF Text Similarity]
    C --> J
    J --> I
```

### 1. Resume Parsing

PyMuPDF extracts readable text from the uploaded PDF without
saving the resume to disk.

### 2. Requirement Extraction

Gemini analyzes the job description and returns relevant skills
in a structured JSON format, along with their priority.

### 3. Hybrid Retrieval

I combine keyword matching with semantic search to find relevant
resume content for each extracted requirement.

Keyword matching helps identify technical terms and abbreviations,
while semantic search helps retrieve related concepts.

### 4. Evidence Evaluation

Gemini evaluates the retrieved evidence and assigns one of three
statuses:

- Matched
- Partial
- Not Found

The application also checks whether quoted evidence actually
exists in the retrieved resume content.

### 5. Scoring

The final dashboard displays traditional text similarity,
weighted skill coverage and supporting evidence.

## Project Structure

```text
ai-resume-jd-matcher/
├── src/
│   ├── __init__.py
│   ├── resume_parser.py
│   ├── skill_extractor.py
│   ├── retriever.py
│   ├── evaluator.py
│   └── matcher.py
├── tests/
│   ├── test_matcher.py
│   ├── test_retriever.py
│   └── test_pipeline.py
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

I separated the application into smaller modules to make the code
easier to understand, maintain and test independently.

## Getting Started

### Prerequisites

- Python 3.10 or later
- Gemini API key
- Internet connection

### 1. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows using Git Bash:

```bash
source .venv/Scripts/activate
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

### 2. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Configure the API Key

Generate a Gemini API key from:

https://aistudio.google.com/apikey

Create a `.env` file in the project root using `.env.example`
as a reference.

```env
GEMINI_API_KEY=your_api_key_here
```

Keep the API key private and never commit the `.env` file
to GitHub.

### 4. Run the Application

```bash
python -m streamlit run app.py --server.address 127.0.0.1 --server.headless true
```

Open the following URL in your browser:

http://127.0.0.1:8501

The Sentence Transformers embedding model is downloaded
automatically on first use.

## How the Scores Are Calculated

### Text Similarity

This score uses TF-IDF and cosine similarity to measure
vocabulary overlap between the resume and job description.

I retained this approach as a baseline to compare traditional
text matching with evidence-based matching.

### Skill Coverage

Required skills receive more weight than preferred skills.

| Status | Required | Preferred |
|---|---:|---:|
| Matched | 2 | 1 |
| Partial | 1 | 0.5 |
| Not Found | 0 | 0 |

The final score is calculated as:

Skill Coverage = (Earned Points / Maximum Points) × 100

I chose these weights to give more importance to essential
job requirements. They are configurable design decisions,
not official ATS scoring standards.

## Testing

I used Pytest to verify the scoring logic, retrieval behavior
and evidence validation.

Run the tests using:

```bash
python -m pytest tests/ -v
```

Latest local test result:

```text
13 passed in 7.02s
```

The tests cover:

- Identical and unrelated text comparisons
- Empty input handling
- Weighted skill coverage
- Partial matching
- Exact keyword retrieval
- Semantic retrieval
- Duplicate evidence removal
- Rejection of fabricated AI evidence

The pipeline validation test uses mocked AI responses so it
does not consume Gemini API credits.

## Challenges and What I Learned

### Hardcoded Skills

My first implementation used a predefined list of technical
skills. This worked for familiar technologies but was not
flexible enough for different professions.

### Irrelevant NLP Results

I experimented with spaCy to extract skills dynamically.
However, grammatical phrases were not always meaningful
job requirements.

### Semantic Matching Limitations

I then used Gemini for skill extraction and Sentence
Transformers for comparing skill names. During testing,
I noticed that independently extracting skills from both
documents could produce inconsistent terminology and
miss relevant qualifications.

### Evidence-Based Matching

Instead of simply comparing extracted skill names, I changed
the approach to retrieve supporting evidence from the resume
and evaluate it against each job requirement.

This made the results easier to inspect and explain.

Working through these iterations helped me understand that
using an AI model alone is not enough. Retrieval quality,
context, validation and testing are equally important.

## Current Limitations

- Only text-based PDF resumes are supported.
- AI extraction may miss or incorrectly classify requirements.
- Semantic retrieval may overlook relevant resume content.
- Verified quotations do not guarantee correct AI judgments.
- The application depends on Gemini API availability and quotas.
- The scores are estimates, not official ATS scores.

The application is intended for educational purposes and
personal resume assessment, not automated hiring decisions.

## Privacy

Job descriptions and retrieved resume evidence are sent to
the Gemini API for processing.

Users should use anonymized or synthetic resumes and avoid
including sensitive personal information.

API credentials are stored in environment variables and
excluded from version control.

## Future Improvements

- Improve document chunking.
- Add BM25 retrieval and reranking.
- Build a labeled dataset to evaluate matching accuracy.
- Add GitHub Actions for automated testing.
- Monitor API latency and token usage.
- Generate downloadable analysis reports.
- Improve the dashboard design.

## Author

Akarsh Kanaparthi
