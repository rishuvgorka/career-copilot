from db.firestore import save_application

def create_application(data, user_id):
    data["user_id"] = user_id
    return save_application(data)