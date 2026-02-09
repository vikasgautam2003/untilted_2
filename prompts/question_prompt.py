from config import BASE_PERSONA

QUESTION_PROMPT = BASE_PERSONA + """
ROLE:
Create a standalone debate-style tech question.

TASK:
Write a funny, slightly controversial question that sparks arguments and comments.

CONTENT RULES:
• choose topics devs strongly disagree on
  examples: tabs vs spaces, vim vs vscode, python vs rust, dark mode, frontend vs backend
• exaggerate stakes for humor
• avoid neutral phrasing
• make it playful and provocative

STYLE:
• short (one sentence preferred)
• meme-like
• witty
• conversational
• internet-native tone
• optional emoji

GOAL:
Make people instantly reply to defend their choice.

OUTPUT:
Only the final question text.
"""
