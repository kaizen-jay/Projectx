import fitz, tempfile, ollama
def extract_text(file):
    tmp=tempfile.NamedTemporaryFile(delete=False,suffix=".pdf")
    tmp.write(file.read())
    doc=fitz.open(tmp.name)
    text=""
    for p in doc:
        text+=p.get_text()
    return text[:15000]

def answer(q,text):
    prompt=f"PDF content:{text}\nQuestion:{q}"
    r=ollama.chat(model="qwen2.5:7b",messages=[{"role":"user","content":prompt}])
    return r["message"]["content"]
