"""
AI Resume Relevance Evaluator - Streamlit MVP
Analyzes resume text against job roles and provides relevance scoring
"""

import streamlit as st
import re
from collections import Counter
from keywords_db import JOB_KEYWORDS

# Page configuration
st.set_page_config(
    page_title="Resume Relevance Evaluator",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .metric-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
    .matched {
        color: #28a745;
        font-weight: bold;
    }
    .missing {
        color: #dc3545;
        font-weight: bold;
    }
    .weak {
        color: #ffc107;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

# Title and description
st.title("📄 AI Resume Relevance Evaluator")
st.markdown("""
Evaluate your resume against job roles and get insights on:
- **Relevance Score** - How well your resume matches the role
- **Matched Keywords** - Skills and terms you've included
- **Missing Keywords** - Important skills to add
- **Weak Keywords** - Terms appearing only once
""")

# Sidebar
st.sidebar.header("ℹ️ About")
st.sidebar.info(
    "This tool helps you assess your resume's relevance to a job role. "
    "Paste your resume text and select a job role to get started!"
)

# Main content
col1, col2 = st.columns(2)

with col1:
    st.subheader("📝 Resume Input")
    resume_text = st.text_area(
        "Paste your resume content here:",
        placeholder="Paste your full resume text...",
        height=200,
        label_visibility="collapsed"
    )

with col2:
    st.subheader("🎯 Job Role Selection")
    selected_role = st.selectbox(
        "Select a job role:",
        options=list(JOB_KEYWORDS.keys()),
        label_visibility="collapsed"
    )

# Analysis button
if st.button("🔍 Analyze Resume", type="primary", use_container_width=True):
    if not resume_text.strip():
        st.error("❌ Please paste your resume content first!")
    else:
        # Normalize resume text
        resume_lower = resume_text.lower()
        
        # Get keywords for selected role
        keywords = JOB_KEYWORDS[selected_role]
        
        # Count keyword occurrences
        keyword_counts = {}
        for keyword in keywords:
            # Use word boundaries to avoid partial matches
            pattern = r'\b' + re.escape(keyword.lower()) + r'\b'
            matches = len(re.findall(pattern, resume_lower))
            keyword_counts[keyword] = matches
        
        # Categorize keywords
        matched_keywords = [kw for kw, count in keyword_counts.items() if count > 0]
        strong_keywords = [kw for kw, count in keyword_counts.items() if count >= 2]
        weak_keywords = [kw for kw, count in keyword_counts.items() if count == 1]
        missing_keywords = [kw for kw, count in keyword_counts.items() if count == 0]
        
        # Calculate relevance score
        matched_count = len(matched_keywords)
        total_keywords = len(keywords)
        relevance_score = (matched_count / total_keywords) * 100 if total_keywords > 0 else 0
        
        # Display results
        st.divider()
        st.subheader("📊 Analysis Results")
        
        # Relevance score - large display
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric(
                "📈 Relevance Score",
                f"{relevance_score:.1f}%",
                delta=f"Target: {total_keywords} keywords"
            )
        with col2:
            st.metric(
                "✅ Matched Keywords",
                matched_count,
                delta=f"of {total_keywords}"
            )
        with col3:
            st.metric(
                "🟢 Strong Keywords",
                len(strong_keywords),
                delta="(appeared 2+ times)"
            )
        with col4:
            st.metric(
                "🔴 Missing Keywords",
                len(missing_keywords),
                delta="(important to add)"
            )
        
        st.divider()
        
        # Keywords breakdown
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("✅ Matched Keywords")
            if matched_keywords:
                # Sort by strength (strong first, then weak)
                sorted_matched = sorted(
                    matched_keywords,
                    key=lambda x: (-keyword_counts[x], x)
                )
                for keyword in sorted_matched:
                    count = keyword_counts[keyword]
                    if count >= 2:
                        st.success(f"🟢 **{keyword}** (appeared {count} times) - Strong")
                    else:
                        st.warning(f"🟡 **{keyword}** (appeared {count} time) - Weak")
            else:
                st.info("No keywords matched yet. Consider adding more relevant skills.")
        
        with col2:
            st.subheader("❌ Missing Keywords")
            if missing_keywords:
                st.warning(f"You're missing {len(missing_keywords)} important keywords:")
                # Display in columns for better readability
                for i, keyword in enumerate(missing_keywords, 1):
                    st.text(f"{i}. {keyword}")
            else:
                st.success("🎉 Excellent! You have all the key keywords for this role!")
        
        # Score interpretation
        st.divider()
        st.subheader("💡 Score Interpretation")
        
        if relevance_score >= 80:
            st.success(f"🌟 **Excellent Match ({relevance_score:.1f}%)** - Your resume is well-aligned with this role!")
        elif relevance_score >= 60:
            st.info(f"👍 **Good Match ({relevance_score:.1f}%)** - Your resume covers most key areas. Consider adding the missing keywords.")
        elif relevance_score >= 40:
            st.warning(f"⚠️ **Moderate Match ({relevance_score:.1f}%)** - Your resume needs improvements. Focus on adding missing keywords.")
        else:
            st.error(f"❌ **Poor Match ({relevance_score:.1f}%)** - Significant improvements needed. Review the missing keywords and update your resume.")
        
        # Recommendations
        st.subheader("💼 Recommendations")
        
        recommendations = []
        
        if len(missing_keywords) > 0:
            missing_count = len(missing_keywords)
            recommendations.append(
                f"📌 Add **{missing_count} important keywords** to your resume: {', '.join(missing_keywords[:5])}{'...' if missing_count > 5 else ''}"
            )
        
        if len(weak_keywords) > 0:
            recommendations.append(
                f"🔗 **Strengthen weak keywords**: {', '.join(weak_keywords[:3])} appear only once. Try to mention them multiple times or in different contexts."
            )
        
        if relevance_score >= 80:
            recommendations.append(
                "✨ Great job! Your resume is highly relevant. Focus on refining job-specific projects and achievements."
            )
        
        if not recommendations:
            recommendations.append("✅ No specific recommendations - your resume is well-optimized!")
        
        for i, rec in enumerate(recommendations, 1):
            st.info(rec)

# Footer
st.divider()
st.markdown("""
---
**Note:** This is an MVP using keyword-based matching. 
Future enhancements will include PDF upload, semantic similarity scoring, and AI-powered suggestions.
""")
