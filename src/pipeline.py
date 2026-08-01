from .classifier import classify_message
from .data_loader import load_csv
from .prompt import build_prompt
from .retriever import retrieve_context
from .utils import save_output


def run_pipeline() -> None:
    messages = load_csv("messages.csv")
    context = retrieve_context(messages)
    rows = []
    for row in messages[:10]:
        text = str(row.get("text", ""))
        label = classify_message(text)
        prompt = build_prompt(context, text)
        rows.append({"id": row.get("id", ""), "category": label, "prompt": prompt})

    save_output(rows)
    print("Pipeline completed.")
