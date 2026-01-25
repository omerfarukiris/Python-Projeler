import tkinter 

window = tkinter.Tk()
window.title("Pyhthon Tkinter")
window.minsize(width=500,height=500)

def click_button():
    user_input = my_entry.get()
    print(user_input)

#label: 
my_label = tkinter.Label(
    text="This is a Label"
)
#my_label.config(bg="black",fg="white",font=('Arial',30,'normal'))
#my_label.pack()
my_label.grid(row=0,column=0)
#button
my_button = tkinter.Button(text = "this is a button",command=click_button)
#my_button.pack()
my_button.grid(row=1,column=0)

#entry 
my_entry = tkinter.Entry(width=50)
#my_entry.pack()
my_entry.grid(row=2,column=0)


window.mainloop()