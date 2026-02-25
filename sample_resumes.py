SAMPLE_RESUMES = {
    "software_engineer": """
JOHN DOE
john.doe@email.com | (123) 456-7890 | LinkedIn.com/in/johndoe | GitHub.com/johndoe

PROFESSIONAL SUMMARY
Experienced Software Engineer with 5+ years of experience developing scalable web applications using Python, JavaScript, and cloud technologies. Proficient in building REST APIs, microservices, and contributing to DevOps practices. Strong problem-solving skills and knowledge of data structures and algorithms.

TECHNICAL SKILLS
Languages: Python, JavaScript, TypeScript, Java, C++
Web Frameworks: Django, Flask, React, Node.js, Express
Databases: PostgreSQL, MongoDB, SQL
Cloud & DevOps: AWS, Docker, Kubernetes, CI/CD pipelines, Jenkins
Tools & Platforms: Git, GitHub, GitLab, Webpack, npm, yarn
Methodologies: Agile, Scrum, OOP, Design Patterns, Clean Code principles
Testing: Unit Testing, Pytest, Jest, JUnit

PROFESSIONAL EXPERIENCE

Senior Software Engineer | Tech Company Inc. | Jan 2021 - Present
• Developed and maintained REST APIs using Python Flask and Django, serving 500K+ daily requests
• Designed microservices architecture reducing system latency by 40%
• Implemented CI/CD pipelines using Jenkins and Docker, reducing deployment time from 2 hours to 15 minutes
• Led API integration with third-party services using Python, improving efficiency by 60%
• Mentored 3 junior developers on clean code practices and design patterns
• Implemented comprehensive unit testing with 85% code coverage using Pytest

Software Engineer | StartUp XYZ | Jun 2018 - Dec 2020
• Built full-stack web application using React, Node.js, and MongoDB
• Developed RESTful APIs handling 10M+ transactions monthly
• Containerized application using Docker and orchestrated with Kubernetes on AWS
• Optimized database queries resulting in 50% faster response times
• Implemented automated testing pipeline reducing bugs in production by 35%

EDUCATION
Bachelor of Science in Computer Science
State University | 2018

CERTIFICATIONS
AWS Certified Solutions Architect – Associate
""",
    
    "data_scientist": """
JANE SMITH
jane.smith@email.com | (987) 654-3210 | LinkedIn.com/in/janesmith | GitHub.com/janesmith

PROFESSIONAL SUMMARY
Data Scientist with 4+ years of experience building machine learning models and conducting advanced statistical analysis. Proficient in Python, R, TensorFlow, and PyTorch. Expert in data preprocessing, feature engineering, and model evaluation. Strong background in NLP and deep learning.

TECHNICAL SKILLS
Programming: Python, R, SQL, Jupyter, Pandas, NumPy
Machine Learning: Scikit-learn, TensorFlow, PyTorch, Keras, XGBoost
Data Analysis: Statistical Analysis, Probability, Hypothesis Testing, A/B Testing
Visualization: Matplotlib, Seaborn, Plotly, Tableau, PowerBI
NLP & Deep Learning: NLP models, LSTM, CNN, Transformers
Platforms: AWS, Azure, GCP, Spark, Hadoop
Tools: Git, Jupyter Notebook, MLflow, Apache Airflow

PROFESSIONAL EXPERIENCE

Senior Data Scientist | Analytics Corp | Mar 2021 - Present
• Developed and deployed 8+ production machine learning models using TensorFlow and PyTorch
• Conducted exploratory data analysis on 500M+ records using Pandas and SQL
• Engineered 100+ features for classification model improving accuracy from 75% to 89%
• Implemented NLP models for sentiment analysis achieving 92% precision
• Built real-time data pipeline using Apache Spark processing 1M+ events daily
• Led cross-functional team for model evaluation and hyperparameter tuning
• Created interactive Tableau dashboards for KPI tracking

Data Scientist | Tech Solutions Ltd | Jul 2019 - Feb 2021
• Built deep learning models using TensorFlow and Keras for image classification
• Performed statistical analysis using Python, R, and hypothesis testing
• Developed clustering algorithms using scikit-learn achieving 94% silhouette score
• Created predictive models for regression analysis with R² score of 0.87
• Collaborated on data preprocessing and feature engineering projects
• Implemented cross-validation techniques for robust model evaluation

EDUCATION
Master of Science in Data Science
University of Technology | 2019

CERTIFICATIONS
AWS Certified Machine Learning – Specialty
TensorFlow Developer Certificate
""",
    
    "web_developer": """
ALEX JOHNSON
alex.johnson@email.com | (456) 789-1230 | LinkedIn.com/in/alexjohnson | Portfolio: alexjohnson.dev

PROFESSIONAL SUMMARY
Full Stack Web Developer with 6+ years of experience building responsive web applications and scalable backend systems. Expert in React, Vue, Angular, Node.js, and Express. Passionate about creating user-friendly interfaces and optimizing web performance.

TECHNICAL SKILLS
Frontend: HTML, CSS, JavaScript, React, Vue.js, Angular, TypeScript
Backend: Node.js, Express, Django, Flask, Python
Databases: PostgreSQL, MongoDB, SQL, MySQL
Styling: Bootstrap, Tailwind CSS, Material Design, SASS
Tools: Git, Webpack, npm, Yarn, REST API, GraphQL
Testing: Jest, Enzyme, Cypress, Mocha, Chai
Web Concepts: Responsive Design, UI/UX, Web Accessibility, SEO, Performance Optimization

PROFESSIONAL EXPERIENCE

Senior Web Developer | Digital Agency Pro | Feb 2021 - Present
• Architected and developed 15+ responsive web applications using React with 99.9% uptime
• Designed and implemented REST APIs using Node.js and Express serving 1M+ requests/day
• Implemented web accessibility standards (WCAG 2.1) across all projects
• Optimized web performance reducing load time by 60% through code splitting and lazy loading
• Built real-time features using WebSockets and Socket.io
• Implemented Bootstrap and Tailwind CSS for responsive design on mobile and desktop
• Conducted code reviews and mentored junior developers on best practices

Full Stack Developer | Web Solutions Co | Aug 2018 - Jan 2021
• Developed e-commerce platform using React frontend and Node.js/Express backend
• Created responsive UI components with 95% browser compatibility
• Built RESTful APIs with JWT authentication and authorization
• Implemented automated testing using Jest and Cypress (85% coverage)
• Optimized database queries and indexing improving response time by 40%
• Deployed applications to AWS and managed CI/CD pipelines

EDUCATION
Bachelor of Science in Information Technology
Tech Institute | 2018

CERTIFICATIONS
AWS Certified Cloud Practitioner
""",
}

def get_sample_resume(role_type: str) -> str:
    """Get a sample resume for testing."""
    return SAMPLE_RESUMES.get(role_type, "No sample available")
