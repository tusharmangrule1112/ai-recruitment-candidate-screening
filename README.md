# AI Recruitment & Candidate Screening System

An AI-powered recruitment and candidate screening platform that helps recruiters evaluate resumes against job descriptions, identify relevant skills, compare applicants, and make evidence-based hiring decisions.

The system uses **Python, FastAPI, LangChain, LangGraph, Groq LLM, ChromaDB, and SQLAlchemy** to automate important parts of the initial recruitment screening process.

It extracts candidate information, identifies job-related skills, calculates matching scores, highlights supporting resume evidence, and generates interview questions.

Recruiters remain responsible for reviewing candidates and making final hiring decisions.

---

## Live Project

| Resource | Link |
|---|---|
| Live Dashboard | [Open Dashboard](https://recruitment-screening-pwdo.onrender.com/dashboard/) |
| Swagger API Documentation | [Explore API](https://recruitment-screening-pwdo.onrender.com/docs) |
| Health Check | [Check Application Status](https://recruitment-screening-pwdo.onrender.com/health) |
| GitHub Repository | [View Source Code](https://github.com/tusharmangrule1112/ai-recruitment-candidate-screening) |

**Demo Access:** The hosted dashboard requires recruiter credentials shared privately by the project owner. The service may take a minute to wake up.

---

## Project Overview

Recruitment teams often receive many resumes for a single job opening. Manually comparing resumes with job requirements takes time and makes it difficult to consistently identify relevant candidate experience.

This project provides an AI-assisted screening solution.

Recruiters can:

- Create and manage job descriptions.
- Upload multiple candidate resumes.
- Extract information from PDF and DOCX resumes.
- Identify required and preferred technical skills.
- Compare candidate profiles.
- Calculate weighted matching scores.
- View resume evidence for extracted skills.
- Generate interview questions.
- Record candidate decisions.
- Export screening reports.

The system combines AI-based extraction with Python-based scoring to make the screening process more transparent.

---

## Key Features

### 1. Resume Upload and Processing
- Upload PDF and DOCX resumes.
- Extract resume text automatically.
- Store original PDF documents when available.
- Detect duplicate resumes within a job.
- Manage multiple candidate profiles.

### 2. AI-Based Job Description Analysis
- Extract job titles and locations.
- Identify required technical skills.
- Identify preferred skills.
- Extract experience requirements.
- Generate structured job requirement drafts.
- Allow recruiters to review and edit extracted requirements.

### 3. Candidate Screening
- Analyze candidate skills and experience.
- Match resume evidence against job requirements.
- Calculate weighted candidate scores.
- Rank screened candidates.
- Identify missing and unverified requirements.

### 4. Evidence-Based Matching
- Display supporting resume passages.
- Link extracted skills to original resume text.
- Verify extracted evidence against source documents.
- Identify evidence that requires recruiter confirmation.

### 5. Candidate Comparison
- Compare two screened applicants.
- Review matching scores.
- Identify skill gaps.
- Compare experience evidence.
- Review suggested next steps and recruiter decisions.

### 6. Interview Question Generation
- Generate up to five interview questions.
- Focus on missing required skills.
- Identify unverified experience.
- Provide template-based fallback questions when model output is unavailable.

### 7. Recruiter Decision Management
Recruiters can record:

- Advance
- Hold
- Reject

Additional features:
- Add decision notes.
- Maintain decision history.
- Review previous decisions.
- Detect stale decision updates.

### 8. Screening Report Export
- Export screening results as CSV.
- Print reports or save them as PDF.
- Include active screened candidates from the latest screening run.

---

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | FastAPI |
| AI / LLM | Groq, GPT-OSS 120B |
| AI Framework | LangChain |
| Agent Workflow | LangGraph |
| Vector Retrieval | ChromaDB |
| Database ORM | SQLAlchemy |
| Local Database | SQLite |
| Production Database | PostgreSQL |
| Caching | Redis / Upstash Redis |
| Data Processing | Python |
| Resume Processing | PDF and DOCX extraction |
| API Documentation | Swagger / OpenAPI |
| API Testing | Postman |
| Deployment | Render |
| Version Control | Git and GitHub |

---

## System Architecture

The application follows a modular architecture with separate API, database, agent workflow, and model integration components.

### AI Screening Workflow

1. Job Requirement Extraction
   - Extract skills and experience from the job description.
   - Generate structured requirements.

2. Candidate Evidence Extraction
   - Analyze resume text.
   - Identify relevant skills and experience.
   - Extract supporting evidence.

3. Scoring and Candidate Ranking
   - Calculate weighted matching scores using Python.
   - Retrieve relevant resume passages.
   - Rank candidates based on the screening rubric.

4. Explanation and Recommendation
   - Generate candidate summaries.
   - Identify skill gaps.
   - Suggest possible next steps.
   - Leave final decisions to recruiters.

### Workflow Diagram

```text
        Job Description
               |
               v
     Job Requirement Analysis
               |
               v
       Required Skills
       Preferred Skills
       Experience
               |
               v
       Candidate Resumes
               |
               v
       Resume Text Extraction
               |
               v
      Candidate Evidence Analysis
               |
               v
        Skill Matching
               |
               v
       Weighted Score Calculation
               |
               v
        Candidate Ranking
               |
               v
       Evidence-Based Explanation
               |
               v
       Recruiter Dashboard
               |
               v
       Human Hiring Decision
```

---

## Screening Score Calculation

The project uses Rubric Version 1.3.

The weighted scoring system is:

| Category | Weight |
|---|---:|
| Required Skills | 60% |
| Preferred Skills | 20% |
| Experience | 20% |
| Total | 100% |

### Evidence Scoring

| Evidence Type | Score |
|---|---:|
| Practical work example | 100% |
| Reported practical usage | 75% |
| Skill listed in resume | 50% |
| No supporting evidence | 0% |

### Example Calculation

Suppose a candidate has:

- Required skills score: 50
- Preferred skills score: 0
- Experience: Unknown

Since experience is unknown, it is excluded from the weighted average.

Calculation:

```text
(50 × 0.60 + 0 × 0.20) / 0.80

= 30 / 0.80

= 37.5
```

**Final Screening Score: 37.5**

Unknown experience is flagged for recruiter verification instead of automatically receiving zero.

---

## Project Dashboard

The dashboard provides a central workspace for managing jobs, applicants, screening results, evidence, and recruiter decisions.

![Recruiter Dashboard](docs/recruiter-dashboard.png)

The dashboard supports:
- Job management.
- Resume uploads.
- Candidate screening.
- Candidate comparison.
- Evidence review.
- Interview questions.
- Decision history.
- Report export.

---

## Evaluator Walkthrough

The hosted demo includes synthetic applicants.

1. Open the live dashboard.
2. Sign in using the privately shared recruiter credentials.
3. Select **Backend Developer (demo)**.
4. Open Job Details to review the required skills and experience.
5. Select **Run Screening**.
6. Check whether the analysis mode is AI model or keyword fallback.
7. Select Demo Applicant A.
8. Open Evidence and review the SQL example.
9. Open Resume and verify the original supporting sentence.
10. Select Compare Candidates.
11. Review Demo Applicant B and identify missing experience evidence.
12. Open Interview Questions.
13. Record a Hold or Advance decision with a note.
14. Open History to verify the saved decision.
15. Export the screening report.

The demo uses synthetic applicant information rather than real candidate data.

---

## Installation and Setup

### Prerequisites

Install the following:

- Python 3.11
- Anaconda or Miniconda
- Git
- VS Code (recommended)

### Step 1: Clone Repository

Open Anaconda Prompt or terminal.

```bash
git clone https://github.com/tusharmangrule1112/ai-recruitment-candidate-screening.git
```

Move into the project directory:

```bash
cd ai-recruitment-candidate-screening
```

### Step 2: Create Virtual Environment

```bash
conda create -n aiproject python=3.11 -y
```

Activate environment:

```bash
conda activate aiproject
```

### Step 3: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create the `.env` file:

```bash
copy .env.example .env
```

Configure the required settings inside `.env`.

Keep API keys and database credentials private.

### Step 5: Run Application

```bash
python -m uvicorn app.main:app --reload
```

### Step 6: Open Application

| Service | Local URL |
|---|---|
| Dashboard | http://127.0.0.1:8000/dashboard/ |
| Swagger Docs | http://127.0.0.1:8000/docs |
| Health Check | http://127.0.0.1:8000/health |

On the first local visit, create a recruiter account with a password of at least 12 characters.

The local development setup uses SQLite and can run without PostgreSQL or Redis.

---

## AI Model Configuration

The application integrates Groq through LangChain.

### Model Information

| Parameter | Value |
|---|---|
| Provider | Groq |
| Integration | LangChain Groq |
| Model | openai/gpt-oss-120b |
| Workflow | LangGraph |
| Output | Structured AI responses |

### Environment Configuration

Add the following to your `.env` file:

```env
LLM_PROVIDER=groq
LLM_API_KEY=your-groq-api-key
LLM_MODEL=openai/gpt-oss-120b
```

Restart the FastAPI application after updating the configuration.

**Important:**
- Never upload your API key to GitHub.
- Model calls may send job descriptions and resume text to Groq.
- Only process candidate information when authorized.
- Check the provider's current billing tier and rate limits.
- The application does not control provider-side billing.

### Keyword Fallback

The application can also run without a Groq API key.

In this case:

```text
analysis_mode: keyword_baseline
llm_status: api_key_missing
```

The keyword baseline allows screening to continue without AI model responses.

---

## Database Configuration

The project supports two database systems.

| Database | Purpose |
|---|---|
| SQLite | Local development |
| PostgreSQL | Production deployment |

SQLAlchemy provides database integration through shared models.

### SQLite

SQLite is configured for local development.

No separate database server installation is required.

### PostgreSQL

To use PostgreSQL locally, configure:

```env
DATABASE_URL=postgresql+psycopg://USER:PASSWORD@localhost:5432/ai_recruitment
```

Make sure PostgreSQL is running and the database exists.

### Redis Caching

Redis is used for short-lived model response caching.

For local development with Docker:

```bash
docker run --rm -p 127.0.0.1:6379:6379 redis:7-alpine
```

Configure the connection using:

```env
REDIS_URL=your-redis-connection-string
```

Cached model responses expire after 15 minutes. Scoring, ranking, and recruiter decisions are not returned from the model cache.

---

## API Documentation

The backend provides REST API endpoints under:

```text
/api/v1
```

Interactive API documentation:

[Open Swagger Documentation](https://recruitment-screening-pwdo.onrender.com/docs)

### Main API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/v1/auth/session` | Check recruiter session |
| POST | `/api/v1/auth/setup` | Create first local recruiter |
| POST | `/api/v1/auth/login` | Recruiter login |
| POST | `/api/v1/auth/logout` | Logout |
| GET | `/api/v1/cache/status` | Check Redis status |
| POST | `/api/v1/jobs` | Create job |
| GET | `/api/v1/jobs` | Get all jobs |
| GET | `/api/v1/jobs/{job_id}` | Get job details |
| POST | `/api/v1/jobs/parse-description` | Analyze job description |
| POST | `/api/v1/candidates` | Create candidate |
| GET | `/api/v1/candidates` | List candidates |
| GET | `/api/v1/candidates/{candidate_id}` | Get candidate details |
| POST | `/api/v1/applications` | Create application |
| GET | `/api/v1/applications` | List applications |
| POST | `/api/v1/jobs/{job_id}/applications/upload` | Upload resume |
| GET | `/api/v1/applications/{application_id}/resume` | Read resume text |
| GET | `/api/v1/applications/{application_id}/resume/pdf` | Open original PDF |
| POST | `/api/v1/jobs/{job_id}/analyze` | Analyze job requirements |
| POST | `/api/v1/candidates/{candidate_id}/analyze` | Analyze candidate |
| POST | `/api/v1/jobs/{job_id}/screen` | Run candidate screening |
| GET | `/api/v1/screening-runs/{run_id}` | Retrieve screening results |
| GET | `/api/v1/jobs/{job_id}/review` | Review job applicants |
| POST | `/api/v1/applications/{application_id}/decisions` | Save recruiter decision |
| GET | `/api/v1/applications/{application_id}/decisions` | View decision history |

The application also provides an interview-question endpoint:

```text
POST /api/v1/screening-runs/{run_id}/applications/{application_id}/questions
```

For request parameters and response schemas, refer to Swagger.

---

## Testing

The project includes automated tests for important application features.

Install development dependencies:

```bash
python -m pip install -r requirements-dev.txt
```

Run tests:

```bash
python -m unittest discover -s tests -v
```

The test suite uses:
- Isolated SQLite database.
- Simulated model responses.
- Redis emulator.
- Automated API and workflow tests.

PostgreSQL integration tests can be executed using a disposable test database configured through `TEST_POSTGRES_URL`.

---

## Deployment on Render

The project includes a `render.yaml` Blueprint configuration.

### Deployment Steps

1. Open Render.
2. Connect your GitHub account.
3. Select the repository:
   `tusharmangrule1112/ai-recruitment-candidate-screening`
4. Create a Blueprint using the branch containing `render.yaml`.
5. Review the proposed web service and database.
6. Configure the following environment variables:
   - `RECRUITER_USERNAME`
   - `RECRUITER_PASSWORD`
   - `REDIS_URL`
   - `LLM_API_KEY`
7. Apply the Blueprint.
8. Wait for deployment to finish.
9. Open the assigned application URL.
10. Check `/health` and `/dashboard/`.

The deployment configuration provisions the production database and initial synthetic demo workspace.

**Deployment Note:** Render free PostgreSQL databases expire after 30 days. Confirm current hosting limits and database availability before scheduling an evaluation.

---

## Project Structure

```text
ai-recruitment-candidate-screening/
│
├── app/
│   ├── agents/
│   │   ├── screening_workflow.py
│   │   └── schemas.py
│   │
│   ├── api/
│   │   └── API routes
│   │
│   ├── db/
│   │   └── Database configuration
│   │
│   ├── models/
│   │   └── Database models
│   │
│   ├── main.py
│   └── settings.py
│
├── docs/
│   └── recruiter-dashboard.png
│
├── postman/
│   └── recruitment.postman_collection.json
│
├── tests/
│
├── .env.example
├── .gitignore
├── README.md
├── ROADMAP.md
├── render.yaml
├── requirements.txt
└── requirements-dev.txt
```

---

## Current Limitations

The current implementation has some limitations:

- The skill analyzer uses a small exact-keyword catalog and configured aliases.
- It does not understand all skill synonyms.
- It does not independently determine a candidate's actual skill proficiency.
- Some extracted experience information requires recruiter verification.
- Scanned image-only PDF resumes are unsupported.
- DOCX uploads retain extracted text rather than an original document.
- AI-generated explanations require human review.

The application is designed to make screening evidence easier to review, not to replace professional recruitment judgment.

---

## Security and Responsible AI

Candidate information must be handled responsibly.

The project follows these principles:

- Use synthetic resumes for public demonstrations.
- Keep recruiter credentials private.
- Never commit API keys or `.env` files.
- Use HTTPS for production.
- Restrict access to candidate documents.
- Process resumes only with appropriate authorization.
- Review AI-generated evidence before making decisions.
- Do not use protected characteristics to score or rank candidates.
- Keep final recruitment decisions under human control.

The system is an initial screening assistant, not an automated hiring decision-maker.

---

## Future Improvements

Potential improvements for future versions:

- Advanced semantic resume matching.
- Larger skill and synonym catalog.
- More accurate experience extraction.
- Improved resume parsing.
- Advanced candidate analytics.
- Additional visualization dashboards.
- Improved screening explainability.
- Expanded automated testing.
- More database and deployment monitoring.

---

## Developer

**Tushar Jitendra Mangarule**

BBA (Computer Application) Graduate | Aspiring Data Scientist & Data Analyst

**Technical Interests:**
- Python Programming
- Data Science
- Data Analysis
- Machine Learning
- Artificial Intelligence
- Generative AI
- Agentic AI

**Connect with me:**

- GitHub: https://github.com/tusharmangrule1112
- LinkedIn: https://www.linkedin.com/in/tushar-mangarule

---

## License

Refer to the repository for license information.

---

**If you find this project useful, consider giving the repository a star!**

Thank you for visiting my project.