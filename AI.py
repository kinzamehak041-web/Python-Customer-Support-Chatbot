while True:
  user=input("you: ").lower().strip()
  if user == "hello":
    print("chatbot: Hello How can I help you")
  elif user == "price":
    print("please visit our pricing page")
  elif user == "support":
    print("chatbot:  How can I assist you")
  elif user == "help":
    print("chatbot: How can I help you")
  elif user == "bye":
    print("Goodbye: have a nice day")
    break
  else:
    print("sorry , I don't understand")