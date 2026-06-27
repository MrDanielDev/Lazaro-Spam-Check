from detector import detect_spam

message = input("Message: ")

if detect_spam(message):
    print("SPAM DETECTED.")
else:
    print("Message is clean.")