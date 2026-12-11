::: {align="center"}
# 🧪 Generative AI --- PR 1: Prompt Lab

### Explore Prompts. Experiment with Gemini. Learn from Feedback.

A Gemini-powered Streamlit application for experimenting with prompt
engineering techniques, testing generation parameters, classifying
airline tweets, and evaluating AI tools.

`<br>`{=html}

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Google
Gemini](https://img.shields.io/badge/Google-Gemini-8E75B2?style=for-the-badge&logo=google&logoColor=white)
![Status](https://img.shields.io/badge/Project-Academic%20PR-0A7B83?style=for-the-badge)

**Generative AI Foundations \| Red & White Skill Education**
:::

------------------------------------------------------------------------

## ✨ About the Project

**Prompt Lab** is a hands-on Generative AI project built using Python,
Streamlit, and Google's Gemini API. It provides an interactive
environment to understand how prompts and model-generation settings
influence AI responses.

The project uses airline customer tweets to explore sentiment
classification and compares different prompting strategies. It also
includes a feedback workflow that helps evaluate responses and identify
opportunities to improve prompts.

### 🎯 Project Objectives

-   Understand the fundamentals of Generative AI and prompt engineering.
-   Connect a Python application with the Google Gemini API.
-   Compare zero-shot, one-shot, few-shot, role-based JSON, and
    reasoning-request prompting approaches.
-   Experiment with temperature, Top-P, and Top-K generation settings.
-   Explore and compare popular AI assistants and productivity tools.
-   Build a Streamlit application with user feedback and a feedback
    dashboard.
-   Evaluate model responses using suitable metrics and practical tests.

------------------------------------------------------------------------

## 🚀 Key Features

  -----------------------------------------------------------------------
  Feature                             Description
  ----------------------------------- -----------------------------------
  🧠 Gemini Integration               Generate AI responses through the
                                      Gemini API.

  ✍️ Prompt Playground                Experiment with different prompting
                                      techniques.

  🎚️ Parameter Experiments            Explore temperature, Top-P, Top-K,
                                      and output-token settings.

  ✈️ Tweet Sentiment Classifier       Classify airline tweets as
                                      Positive, Neutral, or Negative.

  📊 Performance Evaluation           Review accuracy, macro-F1, invalid
                                      outputs, token usage, and latency
                                      when experiments are run.

  ⭐ Feedback Collection              Collect user ratings and optional
                                      comments.

  📈 Feedback Dashboard               Review feedback and compare ratings
                                      across techniques.

  📥 CSV Export                       Download collected feedback for
                                      further analysis.

  🛡️ API Key Protection               Load the Gemini API key from a
                                      local environment file.
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 🖥️ Application Preview

The Streamlit application is organized into four sections:

### 1. Playground

Test prompts, select prompting techniques, adjust available generation
parameters, and inspect the generated response.

### 2. Tweet Classifier

Enter an airline-related tweet and obtain a sentiment prediction:

-   😊 Positive
-   😐 Neutral
-   😠 Negative

The prompt used for classification can also be inspected.

### 3. Feedback Dashboard

Collect and review user ratings, compare feedback by prompting
technique, and download the feedback CSV file.


## 🧰 Technology Stack

  Technology          Purpose
  ------------------- ---------------------------------------------
  Python              Core programming language
  Streamlit           Interactive web application
  Google Gemini API   Generative AI response generation
  Google GenAI SDK    Gemini API integration
  Pandas              Dataset and feedback handling
  Scikit-learn        Classification evaluation metrics
  Matplotlib          Data visualization
  Python-dotenv       Environment-variable and API-key management
  Jupyter Notebook    Experiments, analysis, and documentation

------------------------------------------------------------------------

## 📁 Project Structure

``` text
Generative_AI_PR1/
│
├── .venv/                    # Virtual environment (not committed)
│
├── Generative_AI_PR1/        # Supporting project folder, if used
│
├── Output/                   # Generated experiment outputs
│
├── app.py                    # Main Streamlit application
├── llm_utils.py               # Gemini API and prompt utilities
├── GenAI_PR1.ipynb            # Practical notebook and experiments
│
├── .env                       # Private API key (never upload)
├── .env.example               # Example environment configuration
├── .gitignore                 # Files excluded from Git
├── requirements.txt           # Python dependencies
└── README.md                  # Project documentation
```

*Keep the folder and file names in this tree aligned with the final
structure of your GitHub repository. Add generated CSV files and
screenshots when they are available.*

-----------------------------------------------------------------------

## 🧪 Practical Experiments

The practical notebook is organized around the following study areas.

### Task 1 --- Environment & Gemini API Setup

-   Create and activate a Python virtual environment.
-   Configure environment variables using `python-dotenv`.
-   Connect to Gemini and test a basic text-generation request.
-   Build a basic Streamlit application.

### Task 2 --- Generative AI Fundamentals

-   Understand AI, Machine Learning, Deep Learning, and Generative AI.
-   Explore Business Intelligence, AGI, and Agentic AI.
-   Study the course framework, layers, dimensions, and feedback loop.

### Task 3 --- Gemini Models & AI Studio

-   Explore the evolution of Gemini models.
-   Compare available model families.
-   Test prompts and multimodal capabilities in Google AI Studio.
-   Record the model ID and date on which it was checked.

### Task 4 --- Prompt Engineering

Evaluate these five prompting approaches on the same held-out airline
tweet dataset:

1.  Zero-shot prompting
2.  One-shot prompting
3.  Few-shot prompting
4.  Role-based prompting with structured JSON output
5.  Chain-of-thought request (evaluate the final answer, not private
    reasoning)

**Evaluation metrics:** - Accuracy - Macro-F1 score - Invalid-output
percentage - Token usage - Response latency

### Task 5 --- Generation Parameter Tuning

Experiment with:

-   Temperature
-   Top-P
-   Top-K
-   Seed and determinism, where supported
-   Maximum output tokens
-   Stop sequences, where supported

Compare output diversity and consistency. Record unsupported or rejected
parameters with their actual API error messages.

### Task 6 --- AI Tools Comparison

Explore and compare AI assistants and tools such as:

-   Google Gemini
-   ChatGPT
-   Microsoft Copilot
-   Claude
-   NotebookLM
-   GitHub Copilot
-   Quadratic AI
-   Text2SQL.ai
-   Meta AI and Grok

Also prepare a Custom GPT Blueprint and test a Gemini Gem or equivalent
skill where accessible.

### Task 7 --- Streamlit App & Feedback Loop

-   Build the four application sections.
-   Collect genuine user ratings and comments.
-   Analyze feedback by prompting technique.
-   Identify the lowest-rated prompt and improve it.
-   Compare the prompt before and after improvement.
-   Perform robustness tests using different input types.

-----------------------------------------------------------------------

## ▶️ Demo Video

**Video:** `Add your Google Drive or YouTube (Unlisted) link here`

------------------------------------------------------------------------

## 📌 Project Status

  Component                        Status
  -------------------------------- -------------------------------------
  Project setup and notebook       Prepared
  Gemini API integration           Verify with your configured API key
  Prompt engineering experiments   Run and record actual results
  Parameter experiments            Run and record actual results
  AI tools comparison              Complete with evidence
  Streamlit application            Run and test all four sections
  Feedback collection              Add genuine user ratings
  Screenshots and video            Add final evidence

Update this table to reflect the actual state of your final submission.

------------------------------------------------------------------------

## 🙌 Learning Outcomes

Through this project, I am developing practical experience in:

-   Generative AI and prompt engineering.
-   Working with Google's Gemini API.
-   Building interactive applications using Streamlit.
-   Evaluating AI-generated responses with classification metrics.
-   Understanding model-generation parameters.
-   Comparing AI assistants and tools.
-   Collecting user feedback and improving prompts through
    experimentation.

------------------------------------------------------------------------

## 👩‍💻 Author

**Janki Dholariya**

AI-ML & Data Science Student

