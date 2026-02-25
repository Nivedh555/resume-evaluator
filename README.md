# 📄 AI Resume Relevance Evaluator

An MVP (Minimum Viable Product) tool that analyzes resume text and evaluates it against selected job roles, providing a relevance score and keyword-based feedback.

## 🎯 Features

- **Resume Input**: Paste your resume text directly
- **Job Role Selection**: Choose from 8 predefined job roles
- **Relevance Scoring**: Get a percentage score based on keyword matching
- **Keyword Analysis**:
  - ✅ Matched keywords (with strength indicators)
  - 🔴 Missing keywords (important skills to add)
  - 🟡 Weak keywords (mentioned only once)
- **Smart Recommendations**: Get personalized suggestions for improvement
- **Score Interpretation**: Visual indicators for score quality (Excellent, Good, Moderate, Poor)

## 📋 Supported Job Roles

1. **Software Engineer** - 30 keywords covering languages, frameworks, tools, and concepts
2. **Data Scientist** - 30 keywords for ML, Python, data analysis
3. **Web Developer** - 30 keywords for frontend, backend, and full-stack development
4. **DevOps Engineer** - 30 keywords for containerization, CI/CD, cloud platforms
5. **Product Manager** - 25 keywords for product strategy and management
6. **UI/UX Designer** - 25 keywords for design tools and concepts
7. **QA Engineer** - 30 keywords for testing and quality assurance
8. **Business Analyst** - 25 keywords for analysis and business processes

## 🚀 Getting Started

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Installation

1. **Clone or navigate to the project directory**
   ```bash
   cd codeathon
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

## 📊 How It Works

### Scoring Logic

1. **Keyword Matching**: The system searches for each job role's keywords in your resume (case-insensitive, whole-word match)
2. **Score Calculation**: `(Matched Keywords / Total Keywords) × 100`
3. **Keyword Classification**:
   - **Strong**: Keyword appears 2 or more times
   - **Weak**: Keyword appears exactly once
   - **Missing**: Keyword not present in resume

### Score Ranges

- **80-100%**: 🌟 Excellent Match
- **60-79%**: 👍 Good Match
- **40-59%**: ⚠️ Moderate Match
- **Below 40%**: ❌ Poor Match

## 📁 Project Structure

```
codeathon/
├── app.py                 # Main Streamlit application
├── keywords_db.py         # Job keywords database
├── requirements.txt       # Python dependencies
├── README.md              # This file
└── .env                   # Environment variables (if needed)
```

## 🔧 Technical Stack

- **Frontend/Backend**: Streamlit (Python)
- **Language**: Python 3.7+
- **Libraries**: 
  - streamlit (UI and web framework)
  - re (Regular expressions for keyword matching)
  - collections (Counter for analysis)

## 💡 How to Use

1. **Paste Your Resume**: Copy your full resume content and paste it into the text area
2. **Select Job Role**: Choose the job role you're targeting from the dropdown
3. **Analyze**: Click the "Analyze Resume" button
4. **Review Results**: 
   - Check your relevance score
   - Identify matched keywords (with strength)
   - Review missing keywords that you should add
   - Read the recommendations section

## 📈 Example Output

```
📊 Analysis Results
├── Relevance Score: 72.5%
├── Matched Keywords: 29 of 40
├── Strong Keywords: 15
└── Missing Keywords: 11

✅ Matched Keywords:
   🟢 python (appeared 5 times) - Strong
   🟢 react (appeared 3 times) - Strong
   🟡 docker (appeared 1 time) - Weak

❌ Missing Keywords:
   1. kubernetes
   2. microservices
   ...
```

## 🎨 UI Features

- **Clean, minimal interface** suitable for demos
- **Color-coded results**: Green (matched), Red (missing), Yellow (weak)
- **Responsive design** that works on desktop and tablet
- **Real-time analysis** with instant feedback
- **Interactive metrics** showing score breakdown

## ⚙️ Configuration

### Adding New Job Roles

Edit `keywords_db.py` and add a new entry to the `JOB_KEYWORDS` dictionary:

```python
JOB_KEYWORDS = {
    "Your New Role": [
        "keyword1", "keyword2", "keyword3",
        # ... more keywords
    ],
    # ... existing roles
}
```

### Modifying Keywords

Simply update the keyword lists in `keywords_db.py` for any role:

```python
"Software Engineer": [
    "python", "java", "javascript",  # Add or remove keywords here
    # ...
]
```

## 📊 Keyword Matching Algorithm

The system uses whole-word regex matching to ensure accuracy:
- Matches are **case-insensitive**
- Uses **word boundaries** (\b) to avoid partial matches
- Counts **multiple occurrences** for strength classification
- Supports **multi-word keywords** (e.g., "machine learning")

## 🔮 Future Enhancements

- [ ] PDF resume upload and parsing
- [ ] AI-based semantic similarity scoring (using embeddings)
- [ ] Personalized improvement suggestions
- [ ] Industry-specific role templates
- [ ] Downloadable resume improvement report
- [ ] Resume comparison feature
- [ ] Job description parsing and matching
- [ ] Historical score tracking
- [ ] Export results as PDF/JSON

## 📝 Success Criteria (MVP)

✅ User can input resume text
✅ User can select a job role
✅ System generates a relevance percentage score
✅ System displays matched and missing keywords clearly

## 🐛 Troubleshooting

### Application won't start
- Ensure Streamlit is installed: `pip install streamlit`
- Check Python version: `python --version` (should be 3.7+)

### No keywords matching
- Verify your resume text contains relevant keywords
- Try a different job role
- Check for formatting issues in resume text

### Port already in use
- Streamlit uses port 8501 by default
- Change port: `streamlit run app.py --server.port 8502`

## 📞 Support

For issues or feature requests, please check the code comments and docstrings.

## 📄 License

This project is part of a codeathon event.

---

**Happy resume improving!** 🚀
