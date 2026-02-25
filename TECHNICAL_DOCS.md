# 📐 Technical Documentation

## Architecture Overview

The AI Resume Relevance Evaluator is built as a lightweight MVP using Streamlit, enabling rapid development and easy deployment.

```
┌─────────────────────────────────────────────┐
│     Streamlit Web Interface (app.py)        │
│  - Resume Text Input                        │
│  - Job Role Selection                       │
│  - Analysis Trigger                         │
│  - Results Visualization                    │
└──────────────────┬──────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────┐
│     Analysis Engine (in app.py)             │
│  - Text Normalization                       │
│  - Regex-based Keyword Matching             │
│  - Scoring Calculation                      │
│  - Result Classification                    │
└──────────────────┬──────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────┐
│     Keywords Database (keywords_db.py)      │
│  - 8 Job Roles                              │
│  - 25-30 Keywords per Role                  │
│  - Role Descriptions                        │
└─────────────────────────────────────────────┘
```

---

## Core Components

### 1. **app.py** (Main Application)
The heart of the application containing the Streamlit UI and analysis logic.

#### Sections:
- **Page Configuration**: Sets up Streamlit page settings (title, layout, theme)
- **Custom CSS**: Styling for results cards and keyword displays
- **UI Components**:
  - Title and description section
  - Sidebar with information
  - Two-column layout (Resume input | Job role selection)
  - Analysis button
- **Analysis Logic**:
  - Text normalization (lowercase conversion)
  - Regex-based keyword matching with word boundaries
  - Keyword categorization (strong, weak, missing)
  - Score calculation
- **Results Display**:
  - Metrics cards (score, matches, strong/missing counts)
  - Keyword breakdown with color coding
  - Score interpretation with visual indicators
  - Personalized recommendations

#### Key Functions:
```python
# Pattern matching with word boundaries
pattern = r'\b' + re.escape(keyword.lower()) + r'\b'
matches = len(re.findall(pattern, resume_lower))
```

### 2. **keywords_db.py** (Data Layer)
Centralized keyword repository for all job roles.

#### Structure:
```python
JOB_KEYWORDS = {
    "Role Name": [
        "keyword1", "keyword2", ...
    ]
}

ROLE_DESCRIPTIONS = {
    "Role Name": "Description text"
}
```

#### Supported Roles:
1. **Software Engineer** (30 keywords)
   - Languages: Python, Java, C++, JavaScript, TypeScript
   - Frameworks: React, Django, Flask, Node.js, Spring
   - Concepts: OOP, Design Patterns, Algorithms, Data Structures
   - Tools: Docker, Kubernetes, AWS, Git, CI/CD

2. **Data Scientist** (30 keywords)
   - Languages: Python, R, SQL
   - Libraries: Pandas, NumPy, Scikit-learn, TensorFlow, PyTorch
   - Concepts: ML, DL, NLP, Statistics, Feature Engineering
   - Tools: Jupyter, Matplotlib, Tableau, AWS

3. **Web Developer** (30 keywords)
   - Frontend: HTML, CSS, JavaScript, React, Vue, Angular
   - Backend: Node.js, Express, SQL, REST API
   - Styling: Bootstrap, Tailwind CSS
   - Concepts: Responsive Design, SEO, Performance

4. **DevOps Engineer** (30 keywords)
   - Containerization: Docker, Kubernetes
   - CI/CD: Jenkins, GitHub Actions, Terraform
   - Cloud: AWS, Azure, GCP
   - Concepts: Infrastructure as Code, Monitoring, Security

5. **Product Manager** (25 keywords)
   - Skills: Strategy, Roadmap, Requirements Analysis
   - Concepts: KPIs, Agile, User Research, Wireframing
   - Tools: JIRA, Analytics, Documentation

6. **UI/UX Designer** (25 keywords)
   - Tools: Figma, Sketch, Adobe XD
   - Skills: Wireframing, Prototyping, Accessibility
   - Concepts: Information Architecture, User Research, Design Systems

7. **QA Engineer** (30 keywords)
   - Testing: Automation, Manual, Functional, Regression
   - Tools: Selenium, Cypress, Jest, Postman
   - Concepts: Test Coverage, Bug Reporting, Performance Testing

8. **Business Analyst** (25 keywords)
   - Skills: Requirements, Analysis, Documentation, Communication
   - Tools: SQL, Excel, PowerBI, Tableau
   - Concepts: Process Improvement, Stakeholder Management

---

## Scoring Algorithm

### Step 1: Text Normalization
```python
resume_lower = resume_text.lower()
```

### Step 2: Keyword Extraction and Counting
```python
pattern = r'\b' + re.escape(keyword.lower()) + r'\b'
matches = len(re.findall(pattern, resume_lower))
```

**Why regex with word boundaries?**
- `\b` ensures whole-word matching (e.g., "Java" won't match "JavaScript")
- Case-insensitive matching
- Handles multiple occurrences

### Step 3: Categorization
```python
keyword_counts = {keyword: count for keyword in keywords}

matched_keywords = [kw for kw, count in keyword_counts.items() if count > 0]
strong_keywords = [kw for kw, count in keyword_counts.items() if count >= 2]
weak_keywords = [kw for kw, count in keyword_counts.items() if count == 1]
missing_keywords = [kw for kw, count in keyword_counts.items() if count == 0]
```

### Step 4: Score Calculation
```python
relevance_score = (matched_count / total_keywords) * 100
```

**Score Distribution:**
- 80-100%: Excellent (🌟)
- 60-79%: Good (👍)
- 40-59%: Moderate (⚠️)
- 0-39%: Poor (❌)

---

## Data Flow

```
User Input
   ↓
Resume Text (pasted)
   ↓
Text Normalization (lowercase)
   ↓
Load Keywords for Selected Role
   ↓
Regex Matching Loop
   ├─ Count occurrences of each keyword
   ├─ Build keyword_counts dictionary
   └─ Get matches count
   ↓
Categorization
   ├─ Extract matched keywords
   ├─ Extract strong keywords (count ≥ 2)
   ├─ Extract weak keywords (count = 1)
   └─ Extract missing keywords (count = 0)
   ↓
Score Calculation
   └─ (matched_count / total_keywords) * 100
   ↓
Display Results
   ├─ Show metrics (score, counts)
   ├─ Display matched keywords with strength
   ├─ Display missing keywords
   └─ Show recommendations
```

---

## Keyword Matching Examples

### Example 1: Exact Match
```
Resume: "I have experience with Python and JavaScript"
Keyword: "python"
Pattern: \bpython\b
Result: ✅ Matched (count: 1)
```

### Example 2: Multiple Mentions
```
Resume: "Python developer with strong Python experience"
Keyword: "python"
Pattern: \bpython\b
Result: ✅ Matched (count: 2) - Strong keyword
```

### Example 3: No Match
```
Resume: "Full-stack developer experienced in web technologies"
Keyword: "kubernetes"
Pattern: \bkubernetes\b
Result: ❌ Missing keyword
```

### Example 4: Partial Match (Avoided)
```
Resume: "Created JavaScript applications"
Keyword: "java"
Pattern: \bjava\b
Result: ❌ Not matched (JavaScript has word boundary issue)
```

---

## File Dependencies

```
app.py
├── imports
│   ├── streamlit
│   ├── re (regex)
│   └── collections
├── dependencies
│   └── keywords_db.py
│       └── JOB_KEYWORDS, ROLE_DESCRIPTIONS
└── optional
    └── sample_resumes.py (for testing)

keywords_db.py
└── (standalone, no dependencies)

sample_resumes.py
└── (standalone utility for testing)
```

---

## Performance Characteristics

### Time Complexity
- Keyword matching: O(n × m) where n = keywords, m = resume length
- With 30 keywords and typical resume (1000-2000 words): ~0.1 seconds
- Meets requirement: **< 3 seconds**

### Space Complexity
- Keywords storage: O(n) where n = total keywords across all roles
- Current: ~220 keywords total across 8 roles
- Memory footprint: < 1 MB

### Scalability
- Can handle 100+ job roles without performance degradation
- Can support 50+ keywords per role
- Suitable for concurrent users on Streamlit cloud

---

## Extensibility Points

### 1. Adding New Job Roles
Edit `keywords_db.py`:
```python
JOB_KEYWORDS["New Role"] = [
    "keyword1", "keyword2", ...
]

ROLE_DESCRIPTIONS["New Role"] = "Description..."
```

### 2. Customizing Keywords
Edit keyword lists in `keywords_db.py`:
```python
"Software Engineer": [
    "python",      # Add new keywords
    "golang",      # Remove or modify
    "rust",        # existing ones
    ...
]
```

### 3. Modifying Scoring Logic
Edit the scoring section in `app.py`:
```python
# Customize strength thresholds
strong_keywords = [kw for kw, count in keyword_counts.items() if count >= 3]  # Was 2
weak_keywords = [kw for kw, count in keyword_counts.items() if count == 1]

# Or use weighted scoring
relevance_score = sum(count for count in keyword_counts.values()) / total_keywords
```

### 4. Changing Score Ranges
Edit the score interpretation section:
```python
if relevance_score >= 90:      # Was 80
    st.success("Outstanding!")
elif relevance_score >= 70:    # Was 60
    st.info("Good Job!")
```

---

## Testing Scenarios

### Test 1: Perfect Match
- Role: Software Engineer
- Resume: Contains all 30 keywords
- Expected Score: 100%

### Test 2: Partial Match
- Role: Software Engineer
- Resume: Contains 20 out of 30 keywords
- Expected Score: ~66.7%

### Test 3: No Match
- Role: Software Engineer
- Resume: "I am a general worker"
- Expected Score: 0%

### Test 4: Strong Keywords
- Role: Data Scientist
- Resume: "Python Python Machine Learning Machine Learning..."
- Expected: Multiple strong keywords

---

## Future Enhancement Architecture

### Phase 2: PDF Upload
```
PDF Input
   ↓
PDF Parser (PyPDF2 or pdfplumber)
   ↓
Text Extraction
   ↓
Current Analysis Engine
```

### Phase 3: Semantic Analysis
```
Resume Text & Keywords
   ↓
Embedding Model (sentence-transformers)
   ↓
Cosine Similarity Calculation
   ↓
Weighted Scoring
   ├─ Keyword Matching: 50%
   ├─ Semantic Similarity: 50%
   └─ Combined Score
```

### Phase 4: Recommendations
```
Missing Keywords + Resume Context
   ↓
NLP Analysis (BERT/GPT)
   ↓
Suggestion Generation
   └─ Where to add keywords
   └─ How to improve content
```

---

## Browser Requirements

- Modern browser (Chrome, Firefox, Safari, Edge)
- JavaScript enabled
- No specific plugins required
- Mobile-friendly responsive design

---

## Deployment Considerations

### Local Development
- Run: `streamlit run app.py`
- Port: 8501 (default)
- No authentication needed for MVP

### Cloud Deployment (Future)
- Streamlit Cloud: Direct GitHub integration
- Docker: Containerize with requirements.txt
- AWS: EC2 + Docker or Lambda + API Gateway
- Environment variables: Use .env file

---

## Security Notes for MVP

✅ Current security posture:
- No data storage (analysis happens in-memory)
- No user data persisted
- No authentication needed for MVP
- Safe regex implementation (no injection vulnerabilities)

⚠️ Future considerations:
- User data privacy (if storing results)
- Rate limiting (if deploying to cloud)
- Input validation (for PDF uploads)
- HTTPS enforcement (for production)

---

## Troubleshooting Guide

### Issue: Regex not matching expected keyword
**Solution**: Ensure keyword uses word boundaries (\b) to avoid partial matches

### Issue: Score calculation seems off
**Solution**: Check that keyword_counts includes all keywords (0 for missing ones)

### Issue: Streamlit errors on module import
**Solution**: Reinstall requirements: `pip install -r requirements.txt`

### Issue: Performance degradation with large resumes
**Solution**: Current algorithm is O(n×m), acceptable for MVP. Future: Use indexed search.

---

## Code Quality Guidelines

- **PEP 8**: Follow Python style guidelines
- **Comments**: Document non-obvious logic
- **Functions**: Keep functions focused and small
- **Testing**: Manual testing with sample resumes
- **Documentation**: Maintain README and inline comments

---

## Maintenance Notes

- Review and update keywords quarterly
- Monitor user feedback for keyword accuracy
- Keep Streamlit version updated
- Archive old versions in git

---

**Last Updated**: February 2026
**MVP Version**: 1.0
