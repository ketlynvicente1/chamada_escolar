"""Sistema de Chamada Escolar
Projeto: chamada_escolar
"""

import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import date

con = sqlite3.connect("chamada.db")
cur = con.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS chamada(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome_aluno TEXT,
    data TEXT,
    presente INTEGER
)
""")
con.commit()

def atualizar():
    for item in tabela.get_children():
        tabela.delete(item)

    cur.execute("SELECT * FROM chamada")
    dados = cur.fetchall()

    for linha in dados:
        tabela.insert("", tk.END, values=linha)

def salvar():
    nome = entrada_nome.get()

    if nome == "":
        messagebox.showwarning("Aviso", "Digite um nome")
        return

    presenca = 1 if var_presente.get() else 0

    cur.execute(
        "INSERT INTO chamada(nome_aluno,data,presente) VALUES(?,?,?)",
        (nome, str(date.today()), presenca)
    )

    con.commit()

    entrada_nome.delete(0, tk.END)
    atualizar()

def excluir():
    selecionado = tabela.focus()

    if not selecionado:
        return

    valores = tabela.item(selecionado)["values"]
    id_registro = valores[0]

    cur.execute("DELETE FROM chamada WHERE id=?", (id_registro,))
    con.commit()

    atualizar()

def editar():
    selecionado = tabela.focus()

    if not selecionado:
        return

    valores = tabela.item(selecionado)["values"]

    nome = entrada_nome.get()
    presenca = 1 if var_presente.get() else 0

    cur.execute(
        "UPDATE chamada SET nome_aluno=?, presente=? WHERE id=?",
        (nome, presenca, valores[0])
    )

    con.commit()
    atualizar()

janela = tk.Tk()
janela.title("Sistema de Chamada")
janela.geometry("800x500")

tk.Label(janela, text="Nome do aluno").pack()

entrada_nome = tk.Entry(janela, width=40)
entrada_nome.pack()

var_presente = tk.BooleanVar()

tk.Checkbutton(
    janela,
    text="Aluno presente",
    variable=var_presente
).pack()

frame = tk.Frame(janela)
frame.pack(pady=10)

tk.Button(frame, text="Salvar", command=salvar).grid(row=0, column=0, padx=5)
tk.Button(frame, text="Editar", command=editar).grid(row=0, column=1, padx=5)
tk.Button(frame, text="Excluir", command=excluir).grid(row=0, column=2, padx=5)

tabela = ttk.Treeview(
    janela,
    columns=("ID", "Nome", "Data", "Presença"),
    show="headings"
)

tabela.heading("ID", text="ID")
tabela.heading("Nome", text="Nome")
tabela.heading("Data", text="Data")
tabela.heading("Presença", text="Presença")

tabela.pack(fill="both", expand=True)

atualizar()

janela.mainloop()
"""Sistema de Chamada Escolar

Projeto desenvolvido em Python utilizando:

- Tkinter
- SQLite3

Funcionalidades:
- Registrar presença
- Registrar falta
- Editar chamada
- Excluir chamada
- Listar alunos e datas

Autor: Seu Nome
"""