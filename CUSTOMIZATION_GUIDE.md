# ⚙️ Customization Guide

## How to Customize the Resume Evaluator

This guide walks you through common customizations without modifying core logic.

---

## 1. Adding New Job Roles

### Step 1: Open `keywords_db.py`

### Step 2: Add to JOB_KEYWORDS dictionary

```python
JOB_KEYWORDS = {
    # ... existing roles ...
    
    "Machine Learning Engineer": [
        "python", "tensorflow", "pytorch", "deep learning",
        "computer vision", "nlp", "scikit-learn", "keras",
        "convolutional neural networks", "rnn", "transformers",
        "jupyter", "pandas", "numpy", "mlops", "production ml",
        "model deployment", "docker", "kubernetes", "aws sagemaker",
        "hyperparameter tuning", "cross validation", "model evaluation",
        "feature engineering", "data augmentation", "transfer learning"
    ],
}
```

### Step 3: Add role description

```python
ROLE_DESCRIPTIONS = {
    # ... existing descriptions ...
    
    "Machine Learning Engineer": "Builds and deploys production machine learning systems",
}
```

### Step 4: Save and test
- No code changes needed in app.py
- New role automatically appears in dropdown

---

## 2. Customizing Keywords for Existing Roles

### Scenario: You think "Cloud Computing" is important for Software Engineers

**Before:**
```python
"Software Engineer": [
    "python", "java", "c++", "javascript", "typescript",
    # ... no cloud computing
]
```

**After:**
```python
"Software Engineer": [
    "python", "java", "c++", "javascript", "typescript",
    "cloud computing",  # Added!
    # ... rest of keywords
]
```

### Tips for Adding Keywords:
- Use lowercase (matching is case-insensitive internally)
- Single words or short phrases (e.g., "machine learning")
- Avoid abbreviations unless they're standard (OK: "OOP", NOT OK: "D3" for "Data Driven Development")
- Aim for 25-30 keywords per role (sweet spot for analysis)

---

## 3. Modifying Score Thresholds

### Current thresholds (in app.py):
```python
if relevance_score >= 80:
    st.success(f"🌟 **Excellent Match ({relevance_score:.1f}%)** - ...")
elif relevance_score >= 60:
    st.info(f"👍 **Good Match ({relevance_score:.1f}%)** - ...")
elif relevance_score >= 40:
    st.warning(f"⚠️ **Moderate Match ({relevance_score:.1f}%)** - ...")
else:
    st.error(f"❌ **Poor Match ({relevance_score:.1f}%)** - ...")
```

### Change to different thresholds:
```python
# More lenient (higher threshold to achieve "Good")
if relevance_score >= 85:
    st.success(...)
elif relevance_score >= 70:  # Was 60
    st.info(...)
# ... rest remains same
```

---

## 4. Changing Keyword Strength Classification

### Current definition (in app.py):
```python
strong_keywords = [kw for kw, count in keyword_counts.items() if count >= 2]
weak_keywords = [kw for kw, count in keyword_counts.items() if count == 1]
```

### Make it stricter (strong = 3+):
```python
strong_keywords = [kw for kw, count in keyword_counts.items() if count >= 3]  # Changed from 2 to 3
weak_keywords = [kw for kw, count in keyword_counts.items() if count == 1]
```

### Make it more lenient (strong = 1+):
```python
strong_keywords = [kw for kw, count in keyword_counts.items() if count >= 1]  # Changed from 2 to 1
weak_keywords = [kw for kw, count in keyword_counts.items() if count == 0]    # Will be empty
```

---

## 5. Customizing UI Colors and Styling

### CSS Customization (in app.py - modify the `st.markdown` section):

**Current:**
```css
.matched {
    color: #28a745;  /* Green */
    font-weight: bold;
}
.missing {
    color: #dc3545;  /* Red */
    font-weight: bold;
}
.weak {
    color: #ffc107;  /* Yellow */
    font-weight: bold;
}
```

**Custom colors example:**
```css
.matched {
    color: #007bff;  /* Blue instead of green */
    font-weight: bold;
}
.missing {
    color: #e83e8c;  /* Pink instead of red */
    font-weight: bold;
}
.weak {
    color: #fd7e14;  /* Orange instead of yellow */
    font-weight: bold;
}
```

---

## 6. Customizing Keyword Matching Rules

### Current: Word boundary matching
```python
pattern = r'\b' + re.escape(keyword.lower()) + r'\b'
```

### Make matching less strict (substring match):
```python
pattern = re.escape(keyword.lower())  # No word boundaries
```

⚠️ Warning: This will match "Java" in "JavaScript"

### Make matching case-sensitive:
```python
pattern = r'\b' + re.escape(keyword) + r'\b'  # Remove .lower()
# And don't lowercase resume:
# resume_lower = resume_text  # Not lowercased
```

---

## 7. Customizing Recommendations

### Current recommendations (in app.py):
```python
recommendations = []

if len(missing_keywords) > 0:
    missing_count = len(missing_keywords)
    recommendations.append(
        f"📌 Add **{missing_count} important keywords**..."
    )

if len(weak_keywords) > 0:
    recommendations.append(
        f"🔗 **Strengthen weak keywords**..."
    )

if relevance_score >= 80:
    recommendations.append(
        "✨ Great job!..."
    )
```

### Add a new recommendation:
```python
if len(strong_keywords) >= len(keywords) * 0.8:  # 80% strong keywords
    recommendations.insert(0, 
        "🏆 Outstanding! Most of your keywords are well-established."
    )
```

---

## 8. Changing Page Layout and Theme

### Current (in app.py):
```python
st.set_page_config(
    page_title="Resume Relevance Evaluator",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)
```

### Alternatives:
```python
# Use centered layout instead of wide
layout="centered"

# Collapsed sidebar by default
initial_sidebar_state="collapsed"

# Change page icon
page_icon="🎯"  # or "📋", "✓", "🚀", etc.

# Add custom theme colors
theme="light"  # or "dark"
```

### Add custom markdown styling:
```python
st.markdown("""
    <style>
    h1 {
        color: #2E86AB;  # Custom color for titles
        text-align: center;
    }
    body {
        background-color: #F0F4F8;
    }
    </style>
""", unsafe_allow_html=True)
```

---

## 9. Modifying Display Format for Results

### Current: Separate columns for matched and missing keywords

### Change to: Tab-based view
```python
tab1, tab2, tab3 = st.tabs(["Matched", "Missing", "Recommendations"])

with tab1:
    st.subheader("✅ Matched Keywords")
    # matched keywords display

with tab2:
    st.subheader("❌ Missing Keywords")
    # missing keywords display

with tab3:
    st.subheader("💡 Recommendations")
    # recommendations display
```

---

## 10. Adding Filters or Filters

### Add difficulty filter (advanced feature):
```python
difficulty = st.radio("Filter by difficulty:", ["All", "Beginner", "Intermediate", "Advanced"])

# Then filter keywords when matching
if difficulty == "Beginner":
    keywords = [kw for kw in keywords if kw not in advanced_keywords]
```

---

## 11. Batch Testing Multiple Resumes

### Create a testing script (optional):
```python
# test_evaluator.py
from keywords_db import JOB_KEYWORDS
from sample_resumes import SAMPLE_RESUMES
import re

def test_resume(resume_text, role):
    keywords = JOB_KEYWORDS[role]
    keyword_counts = {}
    for keyword in keywords:
        pattern = r'\b' + re.escape(keyword.lower()) + r'\b'
        matches = len(re.findall(pattern, resume_text.lower()))
        keyword_counts[keyword] = matches
    
    matched = len([kw for kw, count in keyword_counts.items() if count > 0])
    score = (matched / len(keywords)) * 100
    return score

# Test all sample resumes
for resume_type, resume_text in SAMPLE_RESUMES.items():
    for role in JOB_KEYWORDS.keys():
        score = test_resume(resume_text, role)
        print(f"{resume_type} vs {role}: {score:.1f}%")
```

---

## 12. Export Results to JSON

### Add export functionality:
```python
import json

# After analysis
results = {
    "role": selected_role,
    "score": relevance_score,
    "matched_keywords": matched_keywords,
    "strong_keywords": strong_keywords,
    "weak_keywords": weak_keywords,
    "missing_keywords": missing_keywords,
    "timestamp": str(datetime.now())
}

# Offer download
st.download_button(
    label="Download Results as JSON",
    data=json.dumps(results, indent=2),
    file_name=f"resume_analysis_{selected_role}.json"
)
```

---

## 13. Add Multiple Language Support

### Create multilingual keywords:
```python
JOB_KEYWORDS = {
    "Software Engineer": {
        "en": ["python", "java", "javascript", ...],
        "es": ["python", "java", "javascript", ...],  # Spanish
        "fr": ["python", "java", "javascript", ...],  # French
    }
}
```

---

## Best Practices

✅ **DO:**
- Test changes thoroughly with sample resumes
- Keep keywords current and relevant
- Maintain 25-30 keywords per role
- Document your customizations
- Back up original files before major changes

❌ **DON'T:**
- Remove core keywords from roles
- Add hundreds of keywords (dilutes accuracy)
- Change regex without understanding implications
- Modify without testing

---

## Quick Reference

| What to Change | Where | File |
|---|---|---|
| Add job role | JOB_KEYWORDS dict | keywords_db.py |
| Change keywords | Role keyword list | keywords_db.py |
| Adjust score thresholds | if/elif conditions | app.py |
| Modify UI colors | CSS in st.markdown | app.py |
| Change strength rule | strong_keywords list | app.py |
| Update recommendations | recommendations list | app.py |
| Modify layout | st.set_page_config | app.py |

---

## Examples

### Example 1: Add "Cybersecurity Analyst" role

```python
# In keywords_db.py

JOB_KEYWORDS = {
    # ... existing roles ...
    "Cybersecurity Analyst": [
        "security", "vulnerability", "penetration testing", "firewall",
        "encryption", "threat detection", "incident response", "forensics",
        "network security", "application security", "compliance",
        "risk assessment", "siem", "intrusion detection", "malware analysis",
        "security protocols", "ethical hacking", "ceh", "oscp",
        "wireshark", "metasploit", "burp suite", "nmap",
        "python", "bash", "scripting", "linux"
    ],
}

ROLE_DESCRIPTIONS = {
    # ... existing descriptions ...
    "Cybersecurity Analyst": "Protects organizations from cyber threats and security breaches",
}
```

### Example 2: Make evaluation stricter

Change in app.py:
```python
# Before
strong_keywords = [kw for kw, count in keyword_counts.items() if count >= 2]

# After
strong_keywords = [kw for kw, count in keyword_counts.items() if count >= 3]
```

### Example 3: Add industry focus filter

In app.py:
```python
industry = st.selectbox("Industry Focus:", ["Tech", "Finance", "Healthcare"])

# Filter roles by industry
if industry == "Finance":
    available_roles = ["Business Analyst", "Product Manager"]
else:
    available_roles = list(JOB_KEYWORDS.keys())

selected_role = st.selectbox("Select Role:", available_roles)
```

---

## Support

For complex customizations, refer to:
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Python Regex Guide](https://docs.python.org/3/library/re.html)
- TECHNICAL_DOCS.md in this repository

---

**Happy customizing!** 🎨
