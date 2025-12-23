from tkinter import *
from tkinter.filedialog import *
root=Tk()
root.geometry("650x400")
root.title("Memorizer")

def additem():
    listbox.insert(END,item.get())
    item.delete(0,END)

def deleteitem():
    item=listbox.curselection()
    if item:
        listbox.delete(item)

def openfile():
    f=askopenfile(title='Open File')
    if f:
        listbox.delete(0,END)
        items = f.readlines()
        for item in items:
            listbox.insert(END,item.strip())

def savefile():
    f=asksaveasfile(defaultextension=".txt")
    if f:
        for item in listbox.get(0,END):
            print(item.strip(),file=f)
        listbox.delete(0,END)
 

savebutton=Button(root,text="SAVE",command=savefile)
savebutton.pack(padx=5,pady=5)

addbutton=Button(root,text="ADD",command=additem)
addbutton.pack(padx=5,pady=5)

item=Entry(root,width=35)
item.pack(padx=5,pady=5)

openbutton=Button(root,text="OPEN",command=openfile)
openbutton.pack(side=LEFT,padx=5,pady=5)

deletebutton=Button(root,text="DELETE",command=deleteitem)
deletebutton.pack(side=RIGHT,padx=5,pady=5)

frame=Frame(root)

scrollbar=Scrollbar(frame,orient="vertical")
scrollbar.pack(side=RIGHT,fill=Y)

listbox=Listbox(frame,width=70, yscrollcommand=scrollbar.set, bg='red')

for i in range(1,101):
    listbox.insert(END,"LIST"+str(i))

listbox.pack(side=LEFT,padx=5)
scrollbar.config(command=listbox.yview)


frame.pack(side=RIGHT)



root.mainloop()