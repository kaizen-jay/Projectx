import ollama,json
def generate_quiz(text):
    prompt=f"""Generate 5 MCQs in JSON list format with keys question,options,answer,topic from:{text[:6000]}"""
    try:
        r=ollama.chat(model="qwen2.5:7b",messages=[{"role":"user","content":prompt}])
        return json.loads(r["message"]["content"])
    except:
        return [{"question":"Sample?","options":["A","B"],"answer":"A","topic":"General"}]
