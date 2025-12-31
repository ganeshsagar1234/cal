import tkinter as tk
root=tk.Tk()
root.title("Calculator")
root.configure(bg="Black")
root.resizable(True,False)
entry=tk.Entry(
    root,
    font=("Segoe UI",20),
    fg="Dark grey",
    bd=0,
    justify="right")
entry.grid(row=0,column=0,columnspan=4,padx=12,pady=12,ipady=10)
def press(v):
    entry.insert(tk.End,v)
def clear():
    entry.delete(0,tk.End)
def calc():
    try:
        result=eval(entry.get())
        entry.delete(0,tk.End)
        entry.insert(0,result)
    except:
        entry.delete(0,tk.End)
        entry.insert(0,"Error")
buttons=["7","8","9","/",
         "4","5","6","*",
         "1","2","3","-",
         "0",".","=","+"]
r=1
c=0
for b in buttons:
    cmd=calc if b== "=" else lambda x=b: press(x)
    tk.Button(
        root,
        text=b,
        cmmand=cmd,
        font=("Segoe UI",14),
        width=5,
        height=2,
        bg="Orange" if b in "+-*/=" else "Darkgrey",
        fg="white",
        bd=0)