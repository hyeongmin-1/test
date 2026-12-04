import sys
from pathlib import Path
from helpers import lexical_answer, sample_documents
from llama_index.core import SimpleDirectoryReader

MAX_FILE = 3
MAX_BYTES = 2_000_000
folder = Path(__file__).resolve().parents[1] / "data" / "policies"
files = sorted(str(path) for path in folder.glob("*.txt"))
documents = SimpleDirectoryReader(
    input_files=files, encoding="utf-8", errors="strict"
).load_data()
for document in documents:
    print(document.metadata.get("file_name"), document.text[:60])

documentes = sample_documents()
question = "토론방"
result = lexical_answer(documentes, question)
print("질문: ", question)
print("근거 논문: ", [source["name"] for source in result["sources"]])
print("인용: ", [source["excerpt"] for source in result["sources"]])
if result["answer"]:
    lines = [line for line in result["sources"][0]["text"].splitlines() if line.strip()]
    evidence = lines[1] if len(lines) > 1 else lines[0]
    prompt = f"다음 근거만 사용해 답하세요. \n근거: {evidence}\n질문: {question}"
else:
    prompt = "찾을 수 없습니다. 관련 논문을 가져오세요"

print(prompt)