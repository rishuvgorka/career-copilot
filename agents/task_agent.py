from db.firestore import save_task

def create_task(data, user_id):
    data["user_id"] = user_id
    return save_task(data)