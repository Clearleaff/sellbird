with open('.env.example', 'r') as f:
    content = f.read()

gemini_env = """
# Gemini API Key for AI Studio (required if provider: gemini)
# Get it at: https://aistudio.google.com/
GEMINI_API_KEY=
"""

if "GEMINI_API_KEY" not in content:
    content += gemini_env
    with open('.env.example', 'w') as f:
        f.write(content)
