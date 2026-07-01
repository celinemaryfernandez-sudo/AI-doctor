import tkinter as tk
 
from tkinter import messagebox, filedialog
 
import pandas as pd
 
import pyttsx3
 
from sklearn.feature_extraction.text import CountVectorizer
 
from sklearn.naive_bayes import MultinomialNB
 
model = None
 
vectorizer= None
 
trained = False
 
dataset = None
 
#Lesson 21 && #Lesson 22 add GUI
 
root= tk.Tk()
 
root.title("🧠 AI Doctor - Disease Predictor using Naive Bayes")
 
root.geometry("600x600")
 
root.configure(bg="pink")
 
header= tk.Label(root, text="👨‍⚕️ Welcome to AI Doctor",
 
    font=("Arial", 20, "bold"),
 
    bg="white",
 
    fg="pink")
 
header.pack(pady=10)
 
instructions= tk.Label(root, text="Step 1: Train the AI using a symptoms CSV file\nStep 2: Enter symptoms to predict disease",
 
    font= ("Arial", 14),
 
    bg="white",
 
    fg="pink"
 
)
 
instructions.pack()
 
input_label= tk.Label(root, text="Enter Symptoms (e.g 'fever, cough')", font=("Arial", 12, "bold"),
 
    bg="white"  
 
)
 
input_label.pack(pady=(20,5))
 
entry= tk.Entry(root,width=60, font=("Arial",13))
 
entry.pack(pady=5)
 
result_label=tk.Label(root, text="Predictions will appear here",
 
        font=("Arial",12),
 
        wraplength=550,
 
        bg="white", fg="pink"

 
        )
 
result_label.pack(pady=20)
 
# function to train the model using dataset in CSV
 
def train_model():
 
    global model, vectorizer, trained, dataset
 
    file_path = filedialog.askopenfilename(
 
        title = "Select Training CSV",
 
        filetypes=[("CSV Files", "*.csv")]
 
    )
 
    if not file_path:
 
        return
 
    try:
 
        data = pd.read_csv(file_path)
 
        dataset = list(zip(data['symptoms'], data['disease']))
 
        vectorizer = CountVectorizer()
 
        X=vectorizer.fit_transform(data['symptoms'])
 
        y= data['disease']
 
        model = MultinomialNB()
 
        model.fit(X,y)
 
        trained= True
 
        messagebox.showinfo("Model Trained ✅", "The AI Doctor has been trained successfully!")
 
    except Exception as e:
 
        messagebox.showerror("error", f"Training Failed: {str(e)}")
 
#Lesson 16 Predictions
 
def predict_disease():
 
    global model, vectorizer, trained, dataset
 
    if not trained or vectorizer is None or model is None:
 
        messagebox.showwarning("Model not trained","Please train the model first using CSV FILE")
 
        return
 
    if dataset is None:
 
        messagebox.showwarning("Error", "Dataset not loaded. Please train again.")
 
        return
 
    symptoms_input = entry.get().strip().lower()
 
    if not symptoms_input:
 
        messagebox.showwarning("no input", "please enter symptoms before predicting")
 
        return
 
    input_vector = vectorizer.transform([symptoms_input])
 
    prediction = model.predict(input_vector)[0]
 
    explanations = explain_prediction(symptoms_input, dataset, prediction)
 
    if explanations:
 
         explanation_text = "\n".join(explanations[:3])
 
    else:
 
        explanation_text = "No close matches found."
 
    probabilities = model.predict_proba(input_vector)[0]
 
    confidence = round(max(probabilities)*100,2)
 
    spoken_text = f"Prediction is {prediction} with confidence {confidence} percent"
 
    speak_prediction(spoken_text)
 
    if confidence>=80:
 
        color = "green"
 
        emoji = "🩺"
 
    elif confidence >=50:
 
        color = "orange"
 
        emoji = "🤔"
 
    else:
 
        color = "red"
 
        emoji = "😐"
 
    result_label.config(
 
       text=f"{emoji} Prediction: {prediction}\nConfidence: {confidence}%\n\nWhy:\n{explanation_text}",
 
        fg= color
 
)
 
def reset_all():
 
    global model, vectorizer, trained
 
    model= None
 
    vectorizer= None
 
    trained= False
 
    entry.delete(0,tk.END)
 
    result_label.config(text="Model and input cleared. Start again from Step 1",bg="white",fg="pink")
 
 
train_btn=tk.Button(root, text="Train with CSV", command=train_model,bg="white",fg="pink", font=("Arial",12))
 
train_btn.pack(pady=5)
 
predict_btn=tk.Button(root, text="predict Disease",command=predict_disease,bg="white",fg="pink",font=("Arial",12))
 
predict_btn.pack(pady=5)
 
reset_btn=tk.Button(root, text="Reset All", command=reset_all, bg="white",fg="pink",font=("Arial",12))
 
reset_btn.pack(pady=5)
 
disclaimer=tk.Label(root,text="This tool is for educational purposes only. It does not provide real medical advice. \nAlways consult a qualified doctor for actual diagnosis and treatment.", font=("Arial",12),bg="white",fg="pink",wraplength=550, justify="center")
 
disclaimer.pack(pady=15)
 
 
 
#Lesson 18 EXPLAINABLE AI WITH WORD MATCHING
 
def explain_prediction(user_input, dataset, prediction):
 
    words = user_input.split()
 
    explanation =[]
 
    for s,d in dataset:
 
      if d != prediction:
 
        continue
 
      matched =[w for w in words if w in s.split()]
 
      if matched:
 
       explanation.append(f"Saw {matched}-> guessed {d} ")
 
    return explanation
 
 
#Lesson 20 Adding text to speech functionality
 
def speak_prediction(text):
    rate = input("Choose speed (slow / normal / fast): ").strip().lower()
    if rate not in ["slow", "normal", "fast"]:
       print("Invalid choice. Using normal speed.")
       rate = "normal"
    try:
        import pyttsx3
    except Exception:
        pyttsx3 = None
 
    # Speech speed settings
    if rate == "slow":
        speed = 140
    elif rate == "fast":
        speed = 220
    else:
        speed = 180
 
    # Real TTS
    if pyttsx3 is not None:
        try:
            engine = pyttsx3.init()
            engine.setProperty("rate", speed)
 
            print("SPEAK:", text)
            engine.say(text)
            engine.runAndWait()
 
        except Exception:
            print("TTS engine not available, using simulation.")
            pyttsx3 = None
 
    # Simulation fallback
    if pyttsx3 is None:
 
        if rate == "slow":
            print("SPEAK (slow):")
            for word in text.split():
                print(word)
 
        elif rate == "fast":
            print("SPEAK (fast):")
            print(">>", text)
            print(">>", text)
 
        else:
            print("SPEAK (normal):", text)
    print("How TTS works: text → phonetics → audio waveform.")
 
def aa_l17_confidence_bar():
 
            """
 
            Lesson 17 Additional Activity (CLI): compute best/total confidence and show bar+tag.
 
            """
pairs = []
print("=== Confidence Bar (L17) ===")
 
   
 
print("Starting row input...")
 
for i in range(6):
 
        row = input(f"Row {i+1} (symptoms, disease): ")
 
        if "," in row:
 
            s, d = row.split(",", 1) #it splits the row at the first comma only
 
            pairs.append((s.strip().lower(), d.strip()))
 
def score(user, row_sym): # This function counts how many symptoms match
 
        uw = user.split(); #breaks the user's input into words
 
        rw = row_sym.split() #breaks the row's symptoms into words
 
        return sum(1 for w in uw if w in rw) #This is called Generator expression; Count how many symptoms typed by the user also appear in the dataset row.
 
for t in range(2): #The program allows 2 predictions
 
        user = input("Type symptoms: ").strip().lower()
 
        scores = [score(user, s) for s, _ in pairs] #The underscore _ means: I am ignoring the value". I'm not going to use this value."
 
        total = sum(scores); best_score = max(scores) if scores else 0
 
        best_dis = pairs[scores.index(best_score)][1] if best_score>0 else "Not sure"
 
        conf = (best_score/total)*100 if total>0 else 0
 
        bar = "#"*int(round(conf/10)) + "-"*(10-int(round(conf/10)))
 
        tag = "[HIGH]" if conf>=70 else "[MEDIUM]" if conf>=40 else "[LOW]"
 
        print(f"Prediction: {best_dis} | Confidence: {conf:.1f}% {bar} {tag}")
 
root.mainloop()
 
 
 
 
 
 
 