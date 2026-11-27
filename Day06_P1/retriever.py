from pathlib import Path

def load_documents():

    documents = {}

    folder = Path("Day06_P1/knowledge")
    print(folder)

    for file in folder.glob("*.txt"):

        documents[file.name] = file.read_text(
            encoding="utf-8"
        )

    return documents

