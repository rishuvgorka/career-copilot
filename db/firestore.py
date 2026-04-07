from google.cloud import firestore

db = firestore.Client(project="hackathon-project-492505")

def save_application(data):
    db.collection("applications").add(data)
    return {"status": "application saved"}

def save_task(data):
    db.collection("tasks").add(data)
    return {"status": "task saved"}

def save_note(data):
    db.collection("notes").add(data)
    return {"status": "note saved"}

def save_event(data):
    db.collection("events").add(data)
    return {"status": "event saved"}

def get_tasks(user_id):
    docs = db.collection("tasks").where("user_id", "==", user_id).stream()
    return [doc.to_dict() for doc in docs]

def save_chat(user_id, message, role):
    db.collection("chats").add({
        "user_id": user_id,
        "message": message,
        "role": role  # "user" or "assistant"
    })


def get_chat_history(user_id, limit=5):
    docs = db.collection("chats")\
        .where("user_id", "==", user_id)\
        .stream()

    history = []
    for doc in docs:
        data = doc.to_dict()
        history.append({
            "role": data["role"],
            "content": data["message"]
        })

    return history[-limit:]