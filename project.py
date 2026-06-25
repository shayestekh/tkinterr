from tkinter import *

w=Tk()
w.geometry("800x800")

sr=StringVar(value='pink')

f=Frame(w,padx=0,pady=0,)
f.place(relx=0.3,rely=0.2)

l=Label(f,text="تست شخصيت با رنگ",font=('Bnazanin',30),bg='pink',fg='blue').grid()
l=Label(f,text="يک رنگ انتخاب کنيد",font=('Bnazanin',25),bg='yellow').grid()

r1=Radiobutton(f,text="آبي",bg='blue',value="ارام و منطقي",variable=sr).grid()
r2=Radiobutton(f,text="قرمز",bg='red',value="پر شور",variable=sr).grid()
r3=Radiobutton(f,text="سبز",bg='green',value="صلح طلب",variable=sr).grid()


def show():
    m=sr.get()
    l.config(text=f"شخصيت شما: {m}",font=20,bg='violet')

b=Button(f,text="تاييد",command=show)
b.grid()

l=Label(f)
l.grid()

w.mainloop()

