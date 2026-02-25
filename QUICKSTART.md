# 🚀 Quick Start Guide - Resume Relevance Evaluator

## Installation & Setup (3 minutes)

### Step 1: Install Dependencies
```bash
cd c:\Users\SHAMSREENIR\OneDrive\Desktop\codeathon
pip install -r requirements.txt
```

### Step 2: Run the Application
```bash
streamlit run app.py
```

The app will automatically open in your browser at `http://localhost:8501`

---

## Using the Application (2 minutes)

### Example Workflow:

1. **Paste Resume**: Copy your resume text and paste it into the text area (left side)

2. **Select Job Role**: Choose your target role from dropdown (right side)
   - Software Engineer
   - Data Scientist
   - Web Developer
   - DevOps Engineer
   - Product Manager
   - UI/UX Designer
   - QA Engineer
   - Business Analyst

3. **Click Analyze**: Press the "🔍 Analyze Resume" button

4. **Review Results**:
   - 📈 **Relevance Score**: Your percentage match (0-100%)
   - ✅ **Matched Keywords**: Skills you have
   - 🟢 **Strong Keywords**: Mentioned 2+ times
   - 🔴 **Missing Keywords**: Important skills to add
   - 💡 **Recommendations**: Personalized suggestions

---

## Sample Test Data

### For Software Engineer Role:
Copy this sample resume to test:

```
JOHN DOE
john.doe@email.com

TECHNICAL SKILLS
Languages: Python, JavaScript, Java
Web Frameworks: Django, Flask, React, Node.js
Databases: PostgreSQL, MongoDB, SQL
Cloud: AWS, Docker, Kubernetes
Tools: Git, CI/CD, Agile, Scrum
Testing: Unit Testing, Pytest

EXPERIENCE
Senior Software Engineer
- Developed REST APIs using Python Flask
- Built microservices architecture with Docker
- Implemented CI/CD pipelines with Jenkins
- Strong problem solving and algorithms knowledge
- Led teams following OOP and Design Patterns
```

Expected Result: ~70-75% relevance score for Software Engineer role

---

## Understanding Your Score

| Score Range | Interpretation | Action |
|-----------|-----------------|--------|
| 80-100% | 🌟 Excellent | Your resume is well-optimized |
| 60-79% | 👍 Good | Add a few more keywords |
| 40-59% | ⚠️ Moderate | Significant improvements needed |
| 0-39% | ❌ Poor | Review job requirements |

---

## Tips for Best Results

✅ **DO:**
- Use complete, unformatted resume text
- Include all relevant skills and experience
- Mention technologies and tools you've used
- Use industry-standard terminology

❌ **DON'T:**
- Use special characters or heavy formatting
- Leave resume text blank
- Include only job titles without skills
- Use synonyms that aren't in keyword list

---

## Troubleshooting

**Q: No keywords are matching?**
- Verify resume contains relevant skills
- Try selecting different job role
- Check that resume text is properly formatted

**Q: Port 8501 already in use?**
- Run on different port: `streamlit run app.py --server.port 8502`

**Q: Streamlit not found?**
- Reinstall: `pip install streamlit==1.28.1`

---

## Project Files Overview

```
├── app.py              # Main Streamlit app (UI and logic)
├── keywords_db.py      # 8 job roles with 25-30 keywords each
├── sample_resumes.py   # Sample resumes for testing
├── requirements.txt    # Python dependencies
├── README.md          # Full documentation
├── QUICKSTART.md      # This file
└── .gitignore         # Git configuration
```

---

## Next Steps

1. ✅ Install and run the app
2. ✅ Test with sample resumes
3. ✅ Try your own resume
4. ✅ Collect feedback for improvements

---

## Future Enhancements

- PDF resume upload
- AI-powered semantic analysis
- Industry-specific templates
- Resume download/export

---

**Ready to improve your resume?** 🎯

Run `streamlit run app.py` and get started!
