import os
import requests
from google import genai

with open("pr_diff.txt", "r", encoding="utf-8") as f:
     diff_content = f.read()

if not diff_content.strip():
  print("No changes found.")
  exit(0)

client = genai.Client(api_key=os.environ["GEMINI_API_KEY])

prompt = f"""
You are a senior software engineer reviewing a Github Pull Request.
1. Bugs or logic errors
2. Security vulnerabilities
3. Clean code and performance improvements

Keep your feedback concise, constructive, and  formatted in Markdown.

Git Diff:
{diff_content}
"""


response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt,
)

repo = os.enviorn["REPO NAME"]
pr_number = os.enviorn["PR NUMBER"]
github_token = os.enviorn["GITHUB_TOKEN"]

url = f"https://github.com{repo}/issues/{pr number}/comments"
headers = {
     "Authorization": f"Bearer {github_token}",
     "Accept": "application/vnd.github.v3+json"
}


requests.post(url, json={"body":  f"## AI Code Review\n\n{response.text}"}, headers=headers)
