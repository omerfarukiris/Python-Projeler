from tkinter import * 

window = Tk()
window.title("Tkinter Python")
window.minsize(width=750,height=750)
window.config(padx=20,pady=20)

my_label = Label(text ="my label")
my_label.config(bg="black")
my_label.config(fg="white")
my_label.pack()

def button_clicked():
    print(text.get("1.0",END))

my_button = Button(text="Button",command=button_clicked)
my_button.config(padx=10,pady=10)
my_button.pack()

# 1 
entry = Entry(width=20)
entry.pack()
#multi line:
text = Text(width=30,height=10)
text.focus()
text.pack() 
#scale 
def scale_selected(value):
    print(value)

my_scale = Scale(from_=0,to=50,command=scale_selected)
my_scale.pack()

#spinbox
def spinbox_selected():
    print(my_spinbox.get())

my_spinbox = Spinbox(from_=0,to=50,command=spinbox_selected)
my_spinbox.pack()

#check button
def checkbutton_seleted():
    print(check_state.get())

check_state = IntVar
my_checkbutton = Checkbutton(text="check")
my_checkbutton.pack()

#radio button 
def radio_selected():
    print(radio_checked_state.get())


radio_checked_state = IntVar()
my_radiobutton = Radiobutton(text ="1. Option",value=10,variable=radio_checked_state,command=radio_selected)
my_radiobutton_2 = Radiobutton(text ="2. Option",value=10,variable=radio_checked_state,command=radio_selected)
my_radiobutton.pack()
my_radiobutton_2.pack()
#list
def listbox_selected(event):
    print(my_listbox.get(my_listbox.curselection()))



my_listbox = Listbox()
name_list = ["Atil","ABC","KJF","SSSSfsf"]
for i in range(len(name_list)): 
    my_listbox.insert(i,name_list[i])
my_listbox.bind('<<ListboxSelect>>',listbox_selected)
my_listbox.pack()








window.mainloop()