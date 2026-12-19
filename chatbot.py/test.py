from chatbot import ask_ai

while True:

    user_input = input("You: ")

    if user_input.lower().strip() == "exit":
        break

    answer = ask_ai(user_input)

    print("AI:", answer)
