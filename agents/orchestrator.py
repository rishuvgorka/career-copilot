from agents.primary_agent import plan_tasks
from agents.application_agent import create_application
from agents.task_agent import create_task
from agents.calendar_agent import create_event
from agents.notes_agent import create_note
from agents.retrieval_agent import fetch_tasks
from db.firestore import save_chat, get_chat_history


def format_response(plan, results):
    actions = []
    message_parts = []

    for step, result in zip(plan.get("plan", []), results):
        action = step.get("action")
        details = step.get("details", {})

        if action == "create_application":
            company = details.get("company", "")
            actions.append(f"Application saved for {company}")
            message_parts.append(f"recorded your application for {company}")

        elif action == "create_task":
            actions.append("Task created")
            message_parts.append("set a reminder")

        elif action == "create_event":
            actions.append("Event scheduled")
            message_parts.append("scheduled your event")

        elif action == "save_note":
            actions.append("Note saved")
            message_parts.append("saved your note")

        elif action == "fetch_tasks":
            actions.append("Fetched tasks")
            message_parts.append("retrieved your tasks")

        elif action == "set_reminder":
            actions.append("Reminder set")
            message_parts.append("set a reminder")

    # ✅ Fallback if model output is incomplete
    if not message_parts:
        message_parts.append("processed your request")

    return {
        "message": "Done! I’ve " + " and ".join(message_parts) + ".",
        "actions_executed": actions,
        "data": results
    }


def run_agent(query, user_id):
    # 🔹 Get conversation history
    history = get_chat_history(user_id)

    # 🔹 Save user message
    save_chat(user_id, query, "user")

    # 🔹 Generate plan using LLM
    plan = plan_tasks(query, history)

    if "error" in plan:
        return plan

    results = []
    print("PLAN:", plan)

    for step in plan.get("plan", []):
        action = step.get("action")
        details = step.get("details", {})

        print("Executing:", action, details)

        if action == "create_application":
            results.append(create_application(details, user_id))

        elif action == "create_task":
            results.append(create_task(details, user_id))

        elif action == "create_event":
            results.append(create_event(details, user_id))

        elif action == "save_note":
            results.append(create_note(details, user_id))

        elif action == "fetch_tasks":
            results.append(fetch_tasks({"user_id": user_id}))

        elif action == "set_reminder":
            task_data = {
                "task": details.get("description"),
                "due_date": details.get("target_date")
            }
            results.append(create_task(task_data, user_id))

    # 🔹 Format response
    response = format_response(plan, results)

    # 🔹 Save assistant response
    save_chat(user_id, response.get("message", ""), "assistant")

    return response