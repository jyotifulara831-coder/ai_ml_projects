import tkinter as tk
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression
import datetime

# Training sentences
texts = [
"hello","hi","hey","good morning","good evening",
"how are you","what's up",

"bye","goodbye","see you","see you later",

"thanks","thank you","thx",

"what is your name","tell me your name","who are you",

"what time is it","tell me the time","current time","time now"
]

labels = [
"greeting","greeting","greeting","greeting","greeting",
"greeting","greeting",

"goodbye","goodbye","goodbye","goodbye",

"thanks","thanks","thanks",

"name","name","name",

"time","time","time","time"
]

# Responses
responses = {
"greeting":"Hello! How can I help you?",
"goodbye":"Goodbye! Have a nice day.",
"thanks":"You're welcome!",
"name":"I am an AI chatbot created by Jyoti."
}

# ML model
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(texts)

model = LogisticRegression()
model.fit(X, labels)

# Function for chatbot response
def get_response():

    user_input = entry.get().lower()

    if user_input == "":
        return

    X_test = vectorizer.transform([user_input])
    prediction = model.predict(X_test)[0]

    if prediction == "time":
        response = "Current time is " + datetime.datetime.now().strftime("%H:%M")
    else:
        response = responses[prediction]

    chat_box.insert(tk.END,"You: "+user_input+"\n")
    chat_box.insert(tk.END,"Bot: "+response+"\n\n")

    entry.delete(0, tk.END)

# GUI
root = tk.Tk()
root.title("AI Chatbot")

chat_box = tk.Text(root,height=15,width=50)
chat_box.pack()

entry = tk.Entry(root,width=40)
entry.pack()

send_button = tk.Button(root,text="Send",command=get_response)
send_button.pack()

root.mainloop()