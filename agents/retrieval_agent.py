from db.firestore import get_tasks

def fetch_tasks(data):
    user_id = data.get("user_id")
    return get_tasks(user_id)