from tkinter import *
from tkinter.filedialog import askopenfilename, asksaveasfilename

window = Tk()
window.title("codingal's Text Editor")
window.geometry("600x500")
window.rowconfigure(0, minsize=800, weight=1)

def open_file():
    """Open a file for editing"""
    filepath = askopenfilename(
        filetypes =[("Text Files","*.*Txt Files"),("All files","*.*")] 
    )
    if not filepath:
        return
    txt_edit 
