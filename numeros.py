import sqlite3
import tkinter as tk

conexao = sqlite3.connect(r"G:\\Meu Drive\Aula\\Programação\\Silvio Python e Javascript\\Python\\teste.db")
cursor = conexao.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS dados(num1 TEXT, num2 TEXT)")
conexao.commit()
conexao.close()

def salvar():
    conexao = sqlite3.connect(r"G:\\Meu Drive\\Aula\\Programação\\Silvio Python e Javascript\\Python\\teste.db")
    cursor = conexao.cursor()
    cursor.execute("INSERT INTO dados VALUES(?,?)",(campo1.get(),campo2.get()))
    conexao.commit()
    conexao.close()
    
    campo1.delete(0,tk.END)
    campo2.delete(0,tk.END)

janela = tk.Tk()
janela.title("Informe os Númerros")
janela.geometry("250x180")

tk.Label(janela, text="Número 1").pack()
campo1 = tk.Entry(janela)
campo1.pack()

tk.Label(janela, text="Número 2").pack()
campo2 = tk.Entry(janela)
campo2.pack()
tk.Button(janela,text="Gravar", command=salvar).pack(pady=10)

janela.mainloop()
