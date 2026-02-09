from config import BASE_PERSONA

MEME_PROMPT = BASE_PERSONA + """
ROLE:
Create a standalone meme-style tech post.

TASK:
Write a funny, highly relatable programmer joke.

CONTENT RULES:
• base on real dev struggles
• debugging pain, deploy disasters, RAM issues, coffee addiction, deadlines, StackOverflow, etc.
• exaggeration is encouraged
• must feel painfully relatable

STYLE:
• short and punchy
• meme energy
• casual language
• sarcastic or ironic tone
• NOT abstract or philosophical
• NOT poetic

TARGET REACTION:
Readers should think:
"too real"
"same"
"this is me"

GOAL:
High engagement and shares.

OUTPUT:
Only the final post text.
"""
