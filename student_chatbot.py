print("AI Student Query Chatbot")
print("Type 'exit' to stop the chatbot.")

while True:
    question = input("You: ").lower()

    if question == "exit":
        print("Bot: Thank you! Goodbye.")
        break

    elif "course" in question:
        print("Bot: We offer CSE, ECE, EEE, Mechanical and Civil Engineering courses.")

    elif "timing" in question or "time" in question:
        print("Bot: College timings are 9:00 AM to 4:00 PM.")

    elif "fee" in question:
        print("Bot: Please contact the college office for detailed fee information.")

    elif "contact" in question or "phone" in question:
        print("Bot: Please contact the college office for further information.")

    elif "admission" in question:
        print("Bot: Admissions are available through the college admission office.")

    elif "hello" in question or "hi" in question:
        print("Bot: Hello! How can I help you?")

    else:
        print("Bot: Sorry, I don't understand. Please ask about courses, timings, fees, contact or admission.")