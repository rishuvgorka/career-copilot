from db.firestore import db, save_event
from datetime import datetime

def create_event(data, user_id):
    data["user_id"] = user_id
    if "datetime" not in data:
        return {"error": "Missing datetime"}

    new_time = datetime.strptime(data["datetime"], "%Y-%m-%d %H:%M")

    events = db.collection("events").stream()

    for e in events:
        existing = e.to_dict()
        if "datetime" in existing:
            existing_time = datetime.strptime(existing["datetime"], "%Y-%m-%d %H:%M")

            if abs((existing_time - new_time).total_seconds()) < 3600:
                return {"error": "Time conflict"}

    return save_event(data)