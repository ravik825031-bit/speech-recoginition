import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime
import pyjokes
import os
import time
import tkinter as tk
import threading
import openai
import google.generativeai as genai

    

def sptext():
    while True:
        reconizer=sr.Recognizer()
        with sr.Microphone() as source:
            
            reconizer.adjust_for_ambient_noise(source)
            output_label.config(text="listening...")
            audio = reconizer.listen(source, timeout=5, phrase_time_limit=8)

            try:
                output_label.config(text="recoganizing....")
                data=reconizer.recognize_google(audio)
                
                
                output_label.config(text=f"You said : {data}")
                return(data) 
            except sr.UnknownValueError:
                output_label.config(text="Apki aavaj smj nahi aa rahi ")
                
            



def s(x):
    e=pyttsx3.init()
    voices=e.getProperty('voices')
    output_label.config(text=f"Jarvis: {x}")
    e.setProperty('voice',voices[1].id)
    e.setProperty('rate',150)
    
    e.say(x)        
    e.runAndWait()
    




    
def run():    
    
        while True:
            data1=sptext().lower()
            if" your name" in data1:
                name="my name is jarvis "
                s(name)
            elif" old are you" in data1:
                age= "i am 18 year old"
                s(age)
            elif" time" in data1:
                tim=datetime.datetime.now().strftime('%I:%M:%p')
                s(tim)
            elif"youtube" in data1:
                webbrowser.open("https://www.youtube.com/")
                
            elif"play song" in data1:
                webbrowser.open("https://www.youtube.com/watch?v=GMoDPQ9PJWY&list=RDGMoDPQ9PJWY&start_radio=1")
            
            elif"whatsapp" in data1 :
                webbrowser.open("https://web.whatsapp.com")
                
            
            
            elif"joke" in data1:
                jokes=pyjokes.get_joke(language="en",category="neutral")
                print(jokes)
                s(jokes)
                
            elif"weather" in data1:
                webbrowser.open("https://www.accuweather.com/en/in/rohtak/188421/weather-forecast/188421")
                
            elif "metal price" in  data1:
                webbrowser.open("https://metalpriceapi.com/") 
             
            elif"chat gpt" in data1:
                webbrowser.open("https://chatgpt.com/")
                
            elif "cool" in data1:
                line=(''' ''')
                s(line)
                
            
            
            
                
                
            elif "gemini" in data1:
                try:
                    genai.configure(api_key="your_api key")
                    model = genai.GenerativeModel('gemini-2.0-flash')  # safer model
                    response = model.generate_content('hello jarvis how are you')
                    if hasattr(response, 'text'):
                        s(response.text)
                    else:
                        s("Got response but couldn't read it.")
                        print("Raw response:", response)
                except Exception as e:
                    print("Gemini error:", e)
                    s("Sorry, I had a problem talking to Gemini.")



                
            elif"exit" in data1:
                s("Thank you visit again")
                break
            
            time.sleep(3)


def start_jarvis():
    thread = threading.Thread(target=run)
    thread.daemon = True
    thread.start()

# Create the GUI window
root = tk.Tk()
root.title("Jarvis Voice Assistant")
root.geometry("500x500")
root.configure(bg="black")
#main 
main=tk.Label(root,text=''' welocme back , my favourite human.
 The world feels brighter with your 
    presence. Ready to make some magic 
    together?''',fg='white',bg='black',font=("arial",18))
main.place(x=25,y=220,height=180,width=450)
# Output label
output_label = tk.Label(root, text="Press jarvis to start", fg="lime", bg="black", font=("Arial", 15))
output_label.pack(pady=20)

# Start button
start_button = tk.Button(root, text="Jarvis", command=start_jarvis, font=("Arial", 25,"bold"), bg="gray", fg="white")
start_button.place(x=150,y=130,height=50,width=200)

# Exit button
exit_button = tk.Button(root, text="Exit", command=root.destroy, font=("Arial", 25,"bold"), bg="red", fg="white")
exit_button.place(x=180,y=410,height=50,width=140)

# def greeti():
#     s('''welocme back , my favourite human.
#  The world feels brighter with your 
#     presence. Ready to make some magic ''')
#     output_label.config(text="Yes, I'm here at your serve")
    
# greeti()
# Run the GUI loop
root.mainloop()     