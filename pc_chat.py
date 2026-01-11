import requests

ESP32_URL = "http://192.168.4.1/data"
current_name = None

print("AI Chat Started\n")

while True:
    user = input("You: ").strip()
    low = user.lower()

    # 1️⃣ SAY WHAT DID I LIKE (CHECK FIRST!)
    if "say what did i like" in low and current_name:
        requests.post(ESP32_URL, json={
            "type": "read",
            "name": current_name
        })
        print("AI: Let me recall what you like...")

    # 2️⃣ I AM
    elif low == "i am":
        print("AI: What is your name?")
        name = input("You: ").strip()
        current_name = name

        requests.post(ESP32_URL, json={
            "type": "name",
            "name": name
        })

    # 3️⃣ I LIKE
    elif low.startswith("i like") and current_name:
        like = user[6:].strip()

        requests.post(ESP32_URL, json={
            "type": "like",
            "name": current_name,
            "like": like
        })

        print(f"AI: Okay, you like {like}")

    # 4️⃣ DEFAULT
    else:
        print("AI: Tell me more 🙂")

