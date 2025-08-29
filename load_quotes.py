import json
from pathlib import Path
from main import init_db, Author, Quote

def load_quotes(path:str ="qoutes.json"):
    init_db()
    data = json.loads(Path(path).read_text(encoding='utf-8'))
    created , skipped  = 0 , 0    
    for item in data:
        text = (item.get("quote") or "").strip()
        author_name = (item.get("author") or "").strip()
        tags = item.get("tags") or []

        if not text or not author_name:
            skipped +=1
            continue
        author = Author.objects(fullname=author_name).first()
        if not author:
            skipped += 1
            continue
        exists = Quote.objects(quote=text, author=author).first()
        if exists:
            skipped += 1
            continue   

        Quote(quote=text, author=author, tags=list(dict.fromkeys(tags))).save()
        created += 1

    print(f"Quotes: created={created}, skipped={skipped}")

if __name__ == "__main__":
    load_quotes()     