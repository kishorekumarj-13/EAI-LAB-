import pandas as pd
from google.colab import files
from pathlib import Path

uploaded = files.upload()
df = pd.read_csv("experiment_12_technical_generation.csv")

templates = {
"Average Calculation": '''def list_average(values):
    if not values:
        raise ValueError("List cannot be empty")
    return round(sum(values) / len(values), 2)
''',
"Area of Circle": '''def circle_area(radius):
    if not isinstance(radius, (int, float)) or radius <= 0:
        raise ValueError("Radius must be a positive number")
    return round(3.14159 * radius * radius, 2)
''',
"Email Validation": '''def is_valid_email(email):
    if email.count("@") != 1:
        return False
    local, domain = email.split("@")
    return len(local) > 0 and "." in domain
''',
"Palindrome Check": '''def is_palindrome(word):
    cleaned = word.replace(" ", "").lower()
    return cleaned == cleaned[::-1]
''',
"Vowel Count": '''def count_vowels(sentence):
    return sum(1 for ch in sentence.lower() if ch in "aeiou")
'''
}

output_dir = Path("generated_technical_content")
output_dir.mkdir(exist_ok=True)

print("----- TECHNICAL CONTENT AND PYTHON PROGRAM GENERATION -----")
for _, row in df.iterrows():
    topic = row["Topic"]
    code = templates[topic]
    explanation = (
        f"Topic: {topic}\nAudience: {row['Audience']}\n"
        f"Task: {row['Task_Description']}\n"
        f"Requirements: {row['Requirements']}\n"
        "Approach: validate inputs, process data and present a clear result."
    )
    file_stem = row["Task_ID"].lower()
    (output_dir / f"{file_stem}.py").write_text(code, encoding="utf-8")
    (output_dir / f"{file_stem}_notes.txt").write_text(explanation, encoding="utf-8")
    print(f"\nTask ID: {row['Task_ID']} | Topic: {topic}")
    print(explanation)
    print("Saved:", f"{file_stem}.py", "and", f"{file_stem}_notes.txt")

print("\nTotal generated files:", len(list(output_dir.iterdir())))
print("Template-based generation completed. No external LLM is called.")
