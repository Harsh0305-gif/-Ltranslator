from tkinter import *
from tkinter import ttk
from googletrans import Translator, LANGUAGES

# Translation function
def translate_text(text="Type here", src="English", dest="Hindi"):
    translator = Translator()
    translation = translator.translate(text, src=src, dest=dest)
    return translation.text

# Callback for translation button
def on_translate():
    source_lang = combo_source.get()
    target_lang = combo_target.get()
    input_text = source_text.get(1.0, END).strip()
    if input_text:
        translated = translate_text(text=input_text, src=source_lang.lower(), dest=target_lang.lower())
        dest_text.delete(1.0, END)
        dest_text.insert(END, translated)

# Main window setup
root = Tk()
root.title("Language Translator")
root.geometry("600x700")
root.configure(bg="#f0f4f8")

# Title
Label(root, text="🌐 Language Translator", font=("Helvetica", 28, "bold"), bg="#f0f4f8", fg="#333").pack(pady=20)

# Frame for input
input_frame = Frame(root, bg="#f0f4f8")
input_frame.pack(pady=10)

Label(input_frame, text="Source Text", font=("Helvetica", 14, "bold"), bg="#f0f4f8", fg="#555").grid(row=0, column=0, sticky=W, padx=5)
source_text = Text(input_frame, font=("Helvetica", 12), wrap=WORD, width=65, height=8, bd=2, relief=GROOVE)
source_text.grid(row=1, column=0, columnspan=3, padx=5, pady=5)

# Frame for language selection
lang_frame = Frame(root, bg="#f0f4f8")
lang_frame.pack(pady=10)

Label(lang_frame, text="From:", font=("Helvetica", 12), bg="#f0f4f8").grid(row=0, column=0, padx=5)
combo_source = ttk.Combobox(lang_frame, values=list(LANGUAGES.values()), width=18)
combo_source.set("english")
combo_source.grid(row=0, column=1, padx=5)

Label(lang_frame, text="To:", font=("Helvetica", 12), bg="#f0f4f8").grid(row=0, column=2, padx=5)
combo_target = ttk.Combobox(lang_frame, values=list(LANGUAGES.values()), width=18)
combo_target.set("hindi")
combo_target.grid(row=0, column=3, padx=5)

# Translate button
Button(root, text="Translate", command=on_translate, font=("Helvetica", 14, "bold"), bg="#4CAF50", fg="white", padx=20, pady=5, relief=RAISED, bd=3).pack(pady=20)

# Output frame
output_frame = Frame(root, bg="#f0f4f8")
output_frame.pack(pady=10)

Label(output_frame, text="Translated Text", font=("Helvetica", 14, "bold"), bg="#f0f4f8", fg="#555").grid(row=0, column=0, sticky=W, padx=5)
dest_text = Text(output_frame, font=("Helvetica", 12), wrap=WORD, width=65, height=8, bd=2, relief=GROOVE)
dest_text.grid(row=1, column=0, columnspan=3, padx=5, pady=5)

# Footer
Label(root, text="Built with 💙 using Python & Tkinter", font=("Helvetica", 10), bg="#f0f4f8", fg="#888").pack(pady=10)

# Run the app
root.mainloop()