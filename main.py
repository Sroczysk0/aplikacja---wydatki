import customtkinter


def dodaj_wydatek():
    nazwa = Enazwa_wydatku.get()
    kwota = Ekwota_wydatku.get()

    nazwa_bez_spacji = nazwa.strip()
    if nazwa_bez_spacji == "":
        return label_informacyjny.configure(text = "❌ Podaj nazwę wydatku!")
    elif len(nazwa_bez_spacji) < 3:
        return label_informacyjny.configure(text = "❌ Nazwa musi mieć co najmniej 3 znaki!")
    elif nazwa_bez_spacji.isnumeric():
        return label_informacyjny.configure(text = "❌ Nazwa nie może być liczbą!")
        
    try:
        kwota_float = float(kwota)

        if kwota_float > 0:
            print("dodano kwote")
            Enazwa_wydatku.delete(0, customtkinter.END)
            Ekwota_wydatku.delete(0, customtkinter.END) #usuwa po kliknieciu przycisku od poczatku do konca iteruje
            okno_potwierdzajace = customtkinter.CTkToplevel(app)
            okno_potwierdzajace.title("okno potwierdzajace")
            okno_potwierdzajace.geometry("400x200")
            LPotwierdzenie = customtkinter.CTkLabel(okno_potwierdzajace, text="Dodano Kwote!")
            LPotwierdzenie.grid(row =1, column = 1)
            okno_potwierdzajace.after(2000, okno_potwierdzajace.destroy)
            label_informacyjny.configure(text ="")
        else:
            label_informacyjny.configure(text = "Kwota musi byc wieksza od zera!")
    except ValueError:
        label_informacyjny.configure(text = "Blad! kwota nie jest liczba!")
        

app = customtkinter.CTk()
app.title("Wydatki")
app.geometry("1024x768")

#przycisk do dodawania wydatku
button = customtkinter.CTkButton(app, text="Dodaj wydatek", command=dodaj_wydatek)
button.grid(row = 3, column = 1, padx = 20, pady = 20)

label_informacyjny = customtkinter.CTkLabel(app, text="")
label_informacyjny.grid(row = 4, column = 0, columnspan = 2)

#Label z napisem nazwa wydatku oraz pole do wpisania nazwy wydatku
Lnazwa_wydatku = customtkinter.CTkLabel(app, text="Nazwa wydatku:")
Lnazwa_wydatku.grid(row = 1, column = 0)
Enazwa_wydatku = customtkinter.CTkEntry(app)
Enazwa_wydatku.grid(row = 2, column = 0)

#Label z napisem kwota wydana oraz pole do wpisania wydanej kwoty
Lkwota_wydatku = customtkinter.CTkLabel(app, text="Kwota wydana:")
Lkwota_wydatku.grid(row = 1, column = 1)
Ekwota_wydatku = customtkinter.CTkEntry(app)
Ekwota_wydatku.grid(row = 2, column = 1)
app.mainloop()
