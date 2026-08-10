def chatgpt(message): 
    if "Hi" in message: 
        return "hello there" 
    elif "Bye" in message: 
        return "Have a good day" 
    else: 
        return "I don't understand your message"

message = "Hi gpt" 
response = chatgpt(message) 
print(response)
