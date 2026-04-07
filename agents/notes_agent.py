from db.firestore import save_note

def create_note(data, user_id):
    data["user_id"] = user_id
    return save_note(data)