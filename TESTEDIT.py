from tkinter import *
import math
import tkinter.font as font

inti = Tk()
inti.title("KALKULATOR")
inti.geometry("310x400")
inti["bg"] = "#090000"

myfont = font.Font(size=16)

e = Entry(inti,width=23,borderwidth=0)
e["font"] = myfont
e["bg"] = "#00a5b3"
#columnspan = bentangkolom
#column = kolom
#row = baris
e.grid(row=0,column=0,columnspan=4,padx=20,pady=10)

def angka(nilai):
    sebelum = e.get()
    e.delete(0,END)
    e.insert(0,str(sebelum)+str(nilai))

#operasisnya
def tambah():
    nomor_awal = e.get()
    global n_awal
    global mtk
    n_awal = int(nomor_awal)
    mtk = "penjumlahan"
    e.delete(0,END)
    e.insert(0,str(nomor_awal)+"+")
def kurang():
    nomor_awal = e.get()
    global n_awal
    global mtk
    n_awal = int(nomor_awal)
    mtk = "penjumlahan"
    e.delete(0,END)
    e.insert(0,str(nomor_awal)+"+")
def kali():
    nomor_awal = e.get()
    global n_awal
    global mtk
    n_awal = int(nomor_awal)
    mtk = "penjumlahan"
    e.delete(0,END)
    e.insert(0,str(nomor_awal)+"+")
def bagi():
    nomor_awal = e.get()
    global n_awal
    global mtk
    n_awal = int(nomor_awal)
    mtk = "penjumlahan"
    e.delete(0,END)
    e.insert(0,str(nomor_awal)+"+")
def samadengan():
    nomor_awal = e.get()
    global n_awal
    global mtk
    n_awal = int(nomor_awal)
    mtk = "penjumlahan"
    e.delete(0,END)
    e.insert(0,str(nomor_awal)+"+")
def hapus():
    nomor_awal = e.get()
    global n_awal
    global mtk
    n_awal = int(nomor_awal)
    mtk = "penjumlahan"
    e.delete(0,END)
    e.insert(0,str(nomor_awal)+"+")


tombol1 = Button(inti,text="1",padx=25,pady=20,command=lambda:angka(1))
tombol2 = Button(inti,text="2",padx=25,pady=20,command=lambda:angka(2))
tombol3 = Button(inti,text="3",padx=25,pady=20,command=lambda:angka(3))
tombol4 = Button(inti,text="4",padx=25,pady=20,command=lambda:angka(4))
tombol5 = Button(inti,text="5",padx=25,pady=20,command=lambda:angka(5))
tombol6 = Button(inti,text="6",padx=25,pady=20,command=lambda:angka(6))
tombol7 = Button(inti,text="7",padx=25,pady=20,command=lambda:angka(7))
tombol8 = Button(inti,text="8",padx=25,pady=20,command=lambda:angka(8))
tombol9 = Button(inti,text="9",padx=25,pady=20,command=lambda:angka(9))
tombol0 = Button(inti,text="0",padx=25,pady=20,command=lambda:angka(0))

#tombol operasinya
tamb = Button(inti,text="+",padx=25,pady=20,command=tambah)
kur = Button(inti,text="-",padx=26,pady=20,command=kurang)
kal = Button(inti,text="x",padx=25,pady=20,command=kali)
bag = Button(inti,text="/",padx=25,pady=20,command=bagi)
samdeng = Button(inti,text="=",padx=25,pady=20,command=samadengan)
hap = Button(inti,text="C",padx=25,pady=20,command=hapus)


tombol1.grid(row=1,column=0,pady=2)
tombol2.grid(row=1,column=1,pady=2)
tombol3.grid(row=1,column=2,pady=2)
tombol4.grid(row=2,column=0,pady=2)
tombol5.grid(row=2,column=1,pady=2)
tombol6.grid(row=2,column=2,pady=2)
tombol7.grid(row=3,column=0,pady=2)
tombol8.grid(row=3,column=1,pady=2)
tombol9.grid(row=3,column=2,pady=2)
tombol0.grid(row=4,column=1,pady=2)

#grid operasinya
tamb.grid(row=1,column=3,pady=2)
kur.grid(row=2,column=3,pady=2)
kal.grid(row=3,column=3,pady=2)
bag.grid(row=4,column=3,pady=2)
samdeng.grid(row=4,column=0,pady=2)
hap.grid(row=4,column=2,pady=2)







inti.mainloop()