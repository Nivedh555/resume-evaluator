"""
Job Keywords Database
Contains predefined keywords for various job roles
"""

JOB_KEYWORDS = {
    "Software Engineer": [
        "python", "java", "c++", "javascript", "typescript",
        "react", "node.js", "django", "flask", "spring",
        "sql", "git", "api", "rest", "microservices",
        "docker", "kubernetes", "aws", "azure", "gcp",
        "unit testing", "ci/cd", "agile", "scrum",
        "problem solving", "data structures", "algorithms",
        "oop", "design patterns", "clean code"
    ],
    
    "Data Scientist": [
        "python", "r", "sql", "pandas", "numpy",
        "scikit-learn", "tensorflow", "pytorch", "keras",
        "machine learning", "deep learning", "nlp",
        "data analysis", "statistics", "probability",
        "visualization", "matplotlib", "seaborn", "plotly",
        "exploratory data analysis", "feature engineering",
        "model evaluation", "cross-validation", "tuning",
        "aws", "azure", "gcp", "spark", "hadoop",
        "jupyter", "data preprocessing", "classification",
        "regression", "clustering"
    ],
    
    "Web Developer": [
        "html", "css", "javascript", "react", "vue",
        "angular", "nodejs", "express", "rest api",
        "responsive design", "user interface", "ux",
        "web design", "frontend", "backend", "full stack",
        "git", "webpack", "npm", "yarn", "typescript",
        "sql", "database", "mongodb", "postgresql",
        "testing", "debugging", "performance optimization",
        "web accessibility", "seo", "bootstrap",
        "tailwind", "jquery"
    ],
    
    "DevOps Engineer": [
        "docker", "kubernetes", "jenkins", "ci/cd",
        "aws", "azure", "gcp", "cloud computing",
        "linux", "bash", "shell scripting", "python",
        "infrastructure as code", "terraform", "ansible",
        "monitoring", "logging", "grafana", "prometheus",
        "git", "github", "gitlab", "bitbucket",
        "container orchestration", "networking", "security",
        "automation", "deployment", "scalability",
        "load balancing", "dns", "ssl/tls"
    ],
    
    "Product Manager": [
        "product strategy", "roadmap", "requirements",
        "user research", "market analysis", "competitive analysis",
        "data-driven", "metrics", "kpi", "analytics",
        "agile", "scrum", "sprint planning", "backlog",
        "stakeholder management", "communication",
        "documentation", "wireframing", "prototyping",
        "user stories", "use cases", "mocking",
        "cross-functional", "leadership", "product vision",
        "prioritization", "resource allocation"
    ],
    
    "UI/UX Designer": [
        "figma", "sketch", "adobe xd", "wireframing",
        "prototyping", "user research", "user testing",
        "information architecture", "interaction design",
        "visual design", "design system", "component library",
        "usability", "accessibility", "wcag", "aria",
        "responsive design", "mobile design", "web design",
        "css", "html", "javascript", "design thinking",
        "user journey mapping", "personas", "user flows",
        "color theory", "typography", "layout"
    ],
    
    "QA Engineer": [
        "testing", "test automation", "selenium",
        "junit", "testng", "cypress", "playwright",
        "manual testing", "functional testing", "regression testing",
        "performance testing", "load testing", "stress testing",
        "bug reporting", "test planning", "test cases",
        "quality assurance", "test coverage", "debugging",
        "sql", "database testing", "api testing",
        "postman", "jira", "agile", "continuous integration",
        "smoke testing", "sanity testing"
    ],
    
    "Business Analyst": [
        "requirements gathering", "requirements analysis",
        "documentation", "user stories", "use cases",
        "business process", "process improvement", "workflow",
        "stakeholder management", "communication",
        "data analysis", "sql", "excel", "powerbi",
        "tableau", "reporting", "dashboard", "metrics",
        "problem solving", "critical thinking", "research",
        "presentation", "strategic thinking", "agile",
        "scrum", "testing", "quality assurance"
    ]
}

# Role descriptions for help text
ROLE_DESCRIPTIONS = {
    "Software Engineer": "Builds and maintains software applications using various programming languages and frameworks",
    "Data Scientist": "Analyzes data and builds machine learning models to solve business problems",
    "Web Developer": "Creates web applications and websites using frontend and backend technologies",
    "DevOps Engineer": "Manages infrastructure, deployment pipelines, and cloud services",
    "Product Manager": "Defines product strategy, roadmap, and works with cross-functional teams",
    "UI/UX Designer": "Designs user interfaces and experiences for products and applications",
    "QA Engineer": "Tests software quality and ensures reliability through automated and manual testing",
    "Business Analyst": "Analyzes business requirements and processes to drive improvements"
}
