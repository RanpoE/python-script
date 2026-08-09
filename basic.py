import urllib.request
import json
from textblob import TextBlob # Needs to be installed

# OLLAMA config
OLLAMA_URL = "http://localhost:11434/api/chat"
OLLAMA_MODEL = "qwen2.5-coder:7b"

def ollama_chat(messages):
    if not messages:
        return "No input detected"

    try:
        payload = json.dumps(
                {"model": OLLAMA_MODEL, "messages": messages, "stream": False}
            ).encode()
        req = urllib.request.Request(
                OLLAMA_URL, data=payload, headers={"Content-Type": "application/json"}
            )
        with urllib.request.urlopen(req, timeout=180) as resp:
            return json.load(resp)["message"]["content"].strip()
    except Exception as e:
        print(e)


def check_sentiment(message):
    blob = TextBlob(message)
    if blob.sentiment.polarity >= 0.5:
        return True
    return False


def main():
    running = True
    messages = []
    positive = True
    while running:
        ai_sentiment = ":-) \n" if positive else ":-< \n"
        msg = ai_sentiment if len(messages) > 0 else "How can I serve master? \n"
        user_message = input(msg)
        messages.append({"role": "user", "content": user_message})
        response = ollama_chat(messages)                
        print(f"AI: {response}")
        messages.append({"role": "assistant", "content": response})
        positive = check_sentiment(response)
        if user_message == "bye":
            running = False



if __name__ == "__main__":
    main()
