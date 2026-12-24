"""Prompt templates for retention analysis and topic-wise quiz generation."""

RETENTION_ANALYSIS_PROMPT = """You are an educational retention analyst.
Analyze the learner's study record for the topic "{topic}" and estimate:
1. Retention-risk category (Low, Medium, High)
2. Estimated forgetting window
3. Recommended next revision date
4. Personalized study recommendations
"""

QUIZ_GENERATION_PROMPT = """Generate exactly 10 multiple-choice questions for the topic "{topic}".
Each question must include:
- question text
- 4 distinct options
- 1 correct answer
- a brief explanation
"""
