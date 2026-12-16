
from app.agents.screening_workflow import _get_chat_model

model, status = _get_chat_model()

print("LLM status:", status)

if model is None:
    print("Groq model is not configured.")
else:
    try:
        response = model.invoke(
            "Reply only: AI recruitment screening is connected."
        )
        print("Groq response:", response.content)
        print("SUCCESS: Application can communicate with Groq.")
    except Exception as error:
        print("API request failed:", type(error).__name__, str(error))
