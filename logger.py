import datetime

def log_query(user_query, ai_response):
    with open("chat_logs.txt", "a", encoding="utf-8") as file:
        file.write(f"Time: {datetime.datetime.now()}\n")
        file.write(f"User Query: {user_query}\n")
        file.write(f"AI Response: {ai_response}\n")
        file.write("-" * 60 + "\n")
