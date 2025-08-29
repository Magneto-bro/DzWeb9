import json
from pathlib import Path
from main import init_db, Author

def load_authors(path:str ="authors.json"):
    init_db()
    data = json.loads(Path(path).read_text(encoding='utf-8'))
    created , update = 0 , 0     

    for item in data:
        fullname = item.get("fullname","").strip()
        if not fullname:
            continue

        defaults = {
            "born_date": item.get("born_date", "") or "",
            "born_location": item.get("born_location", "") or "",
            "description": item.get("description", "") or "",
        }

        author = Author.objects(fullname = fullname).first()
        if author:
            changed = False
            for k , v in defaults.items():
                if getattr(author,k) != v:
                    setattr(author,k,v)
                    changed = True
            if changed:
                author.save()
                update +=1

        else:
            Author(fullname=fullname, **defaults).save()
            created += 1
    print(f"Authors: created={created}, update={update}")

if __name__ == "__main__":
    load_authors()