# Example for Level 120: Tkinter news list
import tkinter as tk
from tkinter import ttk

NEWS = [
    {'title': 'Python Course launches', 'summary': 'A short demo news item.'},
    {'title': 'Build Games', 'summary': 'Soon we will build 2D and 3D games.'},
    {'title': 'Localhost App', 'summary': 'Try the local web app example in level 101.'}
]

root = tk.Tk()
root.title('News - Tkinter Demo')
root.geometry('500x300')

listbox = tk.Listbox(root)
for it in NEWS:
    listbox.insert(tk.END, it['title'])
listbox.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

summary_label = tk.Label(root, text='Select an item to see details', anchor='w')
summary_label.pack(side=tk.BOTTOM, fill=tk.X)


def on_select(evt):
    w = evt.widget
    idx = int(w.curselection()[0])
    s = NEWS[idx]['summary']
    summary_label.config(text=s)

listbox.bind('<<ListboxSelect>>', on_select)

root.mainloop()
