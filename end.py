from main import init_db, Author, Quote

init_db()
def search(command,value):
    if command =="author":
        author = Author.objects(fullname=value).first()
        if not author :
            return "Автора не знайдено"
        quotes = Quote.objects(author=author)
    elif command == "tag":
        quotes = Quote.objects(tags=value)
    
    elif command == "tags":
        tags_list = [t.strip() for t in value.split(",")]
        quotes = Quote.objects(tags__all=tags_list)  # всі теги повинні бути присутні
    
    else:
        print("Невідома команда")
        return
    if quotes:
        for q in quotes:
            print(f'"{q.quote}" — {q.author.fullname}')
    else:
        print("Цитат не знайдено")


while True:
    user_input = input("Введіть команду:").strip()
    if not user_input:
        continue
    if user_input.lower() in ["exit", "quit"]:
        break
    
    if ":" not in user_input:
        print("Невірний формат. Використовуйте команда:значення")
        continue

    command, value = user_input.split(":", 1)
    command, value = command.strip(), value.strip()
    search(command, value)
