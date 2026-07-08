





#//////////////////////////////////////#



import tkinter as tk
from tkinter import scrolledtext, messagebox
import speech_recognition as sr
from deep_translator import GoogleTranslator
import threading

# -----------------------------
# Speech Recognizer
# -----------------------------
recognizer = sr.Recognizer()
recording = False


# -----------------------------
# Record Function
# -----------------------------
def record():

    global recording

    recording = True

    try:

        status.config(text="Adjusting Microphone...")
        root.update()

        with sr.Microphone() as source:

            recognizer.adjust_for_ambient_noise(source, duration=1)

            status.config(text="Speak Now...")
            root.update()

            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=10
            )

        if not recording:
            status.config(text="Stopped")
            return

        status.config(text="Recognizing...")
        root.update()

        text = recognizer.recognize_google(audio)

        original_box.delete("1.0", tk.END)
        original_box.insert(tk.END, text)

        english = GoogleTranslator(source="auto", target="en").translate(text)
        hindi = GoogleTranslator(source="auto", target="hi").translate(text)
        gujarati = GoogleTranslator(source="auto", target="gu").translate(text)

        english_box.delete("1.0", tk.END)
        english_box.insert(tk.END, english)

        hindi_box.delete("1.0", tk.END)
        hindi_box.insert(tk.END, hindi)

        gujarati_box.delete("1.0", tk.END)
        gujarati_box.insert(tk.END, gujarati)

        status.config(text="Translation Complete")

    except sr.WaitTimeoutError:
        messagebox.showwarning("Timeout", "No speech detected.")

    except sr.UnknownValueError:
        messagebox.showerror("Error", "Could not understand speech.")

    except sr.RequestError:
        messagebox.showerror("Error", "Speech service unavailable.")

    except Exception as e:
        messagebox.showerror("Error", str(e))

    finally:
        start_btn.config(state=tk.NORMAL)
        stop_btn.config(state=tk.DISABLED)


# -----------------------------
# Start Recording
# -----------------------------
def start_recording():

    start_btn.config(state=tk.DISABLED)
    stop_btn.config(state=tk.NORMAL)

    threading.Thread(target=record).start()


# -----------------------------
# Stop Recording
# -----------------------------
def stop_recording():

    global recording

    recording = False

    status.config(text="Stopping...")


# -----------------------------
# Clear
# -----------------------------
def clear():

    original_box.delete("1.0", tk.END)
    english_box.delete("1.0", tk.END)
    hindi_box.delete("1.0", tk.END)
    gujarati_box.delete("1.0", tk.END)

    status.config(text="Ready")


# -----------------------------
# Create Text Box
# -----------------------------
def create_box(parent, title):

    label = tk.Label(
        parent,
        text=title,
        font=("Arial", 12, "bold")
    )

    label.pack(anchor="w")

    box = scrolledtext.ScrolledText(
        parent,
        height=4,
        width=70,
        font=("Arial", 11)
    )

    box.pack(pady=5)

    return box


# -----------------------------
# GUI
# -----------------------------
root = tk.Tk()

root.title("AI Speech Translator")

root.geometry("750x700")

root.configure(bg="#ECECEC")

title = tk.Label(
    root,
    text="🎤 AI Speech Translator",
    font=("Arial", 20, "bold"),
    bg="#ECECEC",
    fg="blue"
)

title.pack(pady=10)

button_frame = tk.Frame(root, bg="#ECECEC")
button_frame.pack()

start_btn = tk.Button(
    button_frame,
    text="🎤 Start Recording",
    command=start_recording,
    bg="green",
    fg="white",
    font=("Arial", 11, "bold"),
    width=18
)

start_btn.grid(row=0, column=0, padx=10)

stop_btn = tk.Button(
    button_frame,
    text="⏹ Stop",
    command=stop_recording,
    bg="red",
    fg="white",
    font=("Arial", 11, "bold"),
    width=18,
    state=tk.DISABLED
)

stop_btn.grid(row=0, column=1, padx=10)

content = tk.Frame(root, bg="#ECECEC")
content.pack(pady=10)

original_box = create_box(content, "Original Speech")

english_box = create_box(content, "English")

hindi_box = create_box(content, "Hindi")

gujarati_box = create_box(content, "Gujarati")

bottom = tk.Frame(root, bg="#ECECEC")
bottom.pack(pady=10)

tk.Button(
    bottom,
    text="Clear",
    command=clear,
    width=15,
    bg="orange"
).grid(row=0, column=0, padx=10)

tk.Button(
    bottom,
    text="Exit",
    command=root.destroy,
    width=15,
    bg="gray",
    fg="white"
).grid(row=0, column=1, padx=10)

status = tk.Label(
    root,
    text="Ready",
    bg="#ECECEC",
    fg="green",
    font=("Arial", 11, "bold")
)

status.pack(pady=10)

root.mainloop()