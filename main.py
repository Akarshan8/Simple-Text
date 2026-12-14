
import tkinter as tk
from simplifier import simplify_text

# creating the main window

root = tk.Tk()

# title

root.title("SimpleText - Text Simplifier")

# window size

root.geometry("900x600")

# minimum window size

root.minsize(750, 500)

# bg color

root.configure(bg="#F4F5F7")

# main heading

heading = tk.Label(
    root,
    text="SimpleText",
    font=("Arial", 26, "bold"),
    bg="#F4F5F7",
    fg="#222222"
)

heading.pack(pady=(25, 5))

# Short description

description = tk.Label(
    root,
    text="Make your text easier to read and understand",
    font=("Arial", 11),
    bg="#F4F5F7",
    fg="#666666"
)

description.pack(pady=5)

# Text input heading

input_label = tk.Label(
    root,
    text="Enter your text:",
    font=("Arial", 12, "bold"),
    bg="#F4F5F7",
    fg="#333333"
)

input_label.pack(anchor="w", padx=50, pady=(25, 8))

# Main text input box

text_input = tk.Text(
    root,
    height=7,
    width=80,
    font=("Arial", 11),
    bg="white",
    fg="#222222",
    wrap="word",
    relief="solid",
    bd=1
)

text_input.pack(padx=50, pady=5, fill="both", expand=True)

# word counter

word_label = tk.Label(
    root,
    text="Words: 0",
    font=("Arial", 10),
    bg="#F4F5F7",
    fg="#666666"
)

word_label.pack(anchor="e", padx=50, pady=5)

# Output text heading

output_label = tk.Label(
    root,
    text="Simplified text:",
    font=("Arial", 12, "bold"),
    bg="#F4F5F7",
    fg="#333333"
)

output_label.pack(anchor="w", padx=50, pady=(15, 5))

# output text box

text_output = tk.Text(
    root,
    height=7,
    width=80,
    font=("Arial", 11),
    bg="white",
    fg="#222222",
    wrap="word",
    relief="solid",
    bd=1
)

text_output.pack(padx=50, pady=5, fill="both", expand=True)


# function for run button

def run_text():

    text= text_input.get("1.0", tk.END).strip()

    if text == "":
        text_output.delete("1.0", tk.END)
        text_output.insert(tk.END, "Please enter some text first.")
        return

    result = simplify_text(text)

    text_output.delete("1.0", tk.END)
    text_output.insert(tk.END, result)
    #function to clear

def clear_text():

    text_input.delete("1.0", tk.END)

    text_output.delete("1.0", tk.END)

    word_label.config(
        text = "Words: 0 | Characters: 0 | Sentences : 0"
    )

    # Function to copy simplified text

def copy_text():
    text = text_output.get("1.0", "end-1c")
    root.clipboard_clear()
    root.clipboard_append(text)

# function to count words

def count_words(event):

    text = text_input.get("1.0", "end-1c")

    words = text.split()

    total_words = len(words)

    total_characters = len(text)

    sentences = text.count(".") + text.count("!") + text.count("?")

    word_label.config(
       text="Words: " + str(total_words) +
" | Characters: " + str(total_characters)+
 " | Sentences: " + str(sentences)
    )


# checking words when typing

text_input.bind("<KeyRelease>", count_words)

#button frame

button_frame = tk.Frame(root, bg="#F4F5F7")

button_frame.pack(pady=15)

#run button

run_button = tk.Button(
    button_frame,
    text="Run",
    font=("Arial", 11, "bold"),
    bg="#333333",
    fg="white",
    width= 15,
    command= run_text

)

run_button.pack(side="left", padx=10)

#clear Button

clear_button = tk.Button(
    button_frame,
    text="clear",
    font=("Arial", 11, "bold"),
    bg="#DDDDDD",
    fg="#222222",
    width=15,
    command=clear_text
)

clear_button.pack(side="left", padx=10)

# running application

root.mainloop()
