import os
from mongoengine import Document, StringField, ListField, ReferenceField, connect, CASCADE

from dotenv import load_dotenv

load_dotenv()

def init_db():
    uri = os.getenv("MONGODB_URI")
    db_name = os.getenv("MONGODB_DB")
    if not uri or not db_name:
        raise RuntimeError(" .env")
    connect(host=uri, db=db_name)

class Author(Document):
    meta = {
        "collection": "authors",
        "indexes": ["fullname"],
    }
    fullname = StringField(required=True, unique=True)
    born_date = StringField()
    born_location = StringField()
    description = StringField()

class Quote(Document):
    meta = {
        "collection": "quotes",
        "indexes": ["quote", "tags", "author"],
    }
    tags = ListField(StringField())
    author = ReferenceField(Author, reverse_delete_rule=CASCADE)
    quote = StringField(required=True)   