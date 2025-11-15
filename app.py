import requests
from pypdf import PdfReader

def read_file(path):
    if path.endswith(".txt"):
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    elif path.endswith(".pdf"):
        reader = PdfReader(path)
        text = ""
        for page in reader.pages:
            text += page.extract_text()
        return text
    else:
        raise ValueError("Unsupported file type. Use .txt or .pdf")
    
def ollama_query(prompt):
    url = "http://localhost:11434/api/generate"
    model = "gemma3:270m"
    payload = {"model":model, "prompt":prompt, "stream":False}
    
    response = requests.post(url, json=payload)
    return response.json().get("response", "")

def summary(text):
    prompt = f"Summarize this document clearly:\n\n{text}"
    return ollama_query(prompt)

def analyze(text):
    prompt = f"Give key points, topics, and insights from this document:\n\n{text}"
    return ollama_query(prompt)

def main():
    text = read_file("sum.txt")
    print("1.Summary\n2.Analysis")
    choice = int(input("\nSelect an option: "))
    
    if choice == 1:
        output = summary(text)
    elif choice == 2:
        output = analyze(text)
    else:
        print("invalid")
        return
    print(output)
    
if __name__ == "__main__":
    main()