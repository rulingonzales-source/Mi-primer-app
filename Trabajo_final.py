import sqlite3
import re
from tkinter import *
from tkinter import ttk
from tkinter import colorchooser

aplicacion = Tk()
aplicacion.title("Gastos y servicios del hogar")
aplicacion.geometry("400x500")



# Etiqueta con color de fondo y texto
label = Label(aplicacion, text="Planilla Gastos",
        bg="lightblue", fg="darkblue", font=("Arial", 12))
label.grid(row=0, column=2, columnspan=3)

servicio = StringVar()
importe = StringVar()
id_var = StringVar()
# MODELO
def crear_base():
    con = sqlite3.connect("trabajofinal.db")
    return con
crear_base()

def crear_tabla():
    con = crear_base()   
    cursor = con.cursor()
    sql = """CREATE TABLE IF NOT EXISTS gastos (
                id integer PRIMARY KEY AUTOINCREMENT,
                servicio text,
                importe real
            )"""
    cursor.execute(sql)
    con.commit()
    con.close()
crear_tabla()

#CONTROLADOR
def calcular_total():
    con = crear_base()
    cursor = con.cursor()
    cursor.execute("SELECT SUM(importe) FROM gastos")
    total = cursor.fetchone()[0]
    con.close()

    if total is None:
        total = 0

    label_total.config(text=f"Total: {total}")
    
def alta_datos():
    valor_servicio = servicio.get()
    valor_importe = importe.get()
    
    if not re.match(r'^[A-Za-z\s]+$', valor_servicio):
        print("Error: el servicio solo debe contener letras y espacios")
        return

    if not re.match(r'^\d+(\.\d{1,2})?$', valor_importe):
        print("Error: el importe debe ser un número (ej: 100 o 100.50)")
        return
    valor_importe = float(valor_importe)
    con = crear_base()
    cursor = con.cursor()
    dato = (valor_servicio, valor_importe)
    sql = "INSERT INTO gastos (servicio, importe) VALUES (?, ?)"
    cursor.execute(sql, dato)
    con.commit()
    id_real = cursor.lastrowid
    con.close()

    tree.insert("", "end", text=str(id_real), values=(valor_servicio, valor_importe))

    servicio.set("")
    importe.set("")
    calcular_total()
def borrar_por_id():
    id_registro = id_var.get()   # lo dejamos como string
    if id_registro:
        con = crear_base()
        cursor = con.cursor()
        sql = "DELETE FROM gastos WHERE id = ?"
        cursor.execute(sql, (int(id_registro),))  # acá sí lo pasamos a int para SQLite
        con.commit()
        con.close()

        for item in tree.get_children():
            if tree.item(item, "text") == id_registro:  # ahora compara string con string
                tree.delete(item)
                break

        id_var.set("")
        print(f"Registro con id {id_registro} borrado (por Entry)")

        calcular_total()
def borrar_seleccion():
    seleccionado = tree.selection()
    if seleccionado:
        item = seleccionado[0]
        id_registro = tree.item(item, "text")
        con = crear_base()
        cursor = con.cursor()
        sql = "DELETE FROM gastos WHERE id = ?"
        cursor.execute(sql, (id_registro,))
        con.commit()
        con.close() 
        tree.delete(item)
        print(f"Registro con id {id_registro} borrado (por selección)")
        calcular_total()
def modificacion_datos(): 
    id_registro = id_var.get()
    valor_servicio = servicio.get()
    valor_importe = importe.get()

    if id_registro and (valor_servicio or valor_importe):
        # Convertir importe si no está vacío
        if valor_importe.strip() != "":
            valor_importe = float(valor_importe)
        else:
            # Mantener el valor actual en la base si no se ingresa importe
            con = crear_base()
            cursor = con.cursor()
            cursor.execute("SELECT importe FROM gastos WHERE id = ?", (int(id_registro),))
            valor_importe = cursor.fetchone()[0]
            con.close()

        con = crear_base()
        cursor = con.cursor()
        sql = "UPDATE gastos SET servicio = ?, importe = ? WHERE id = ?"
        cursor.execute(sql, (valor_servicio, valor_importe, int(id_registro)))
        con.commit()
        con.close()

        for item in tree.get_children():
            if tree.item(item, "text") == id_registro:
                tree.item(item, values=(valor_servicio, valor_importe))
                break

        print(f"Registro con id {id_registro} modificado")
        servicio.set("")
        importe.set("")
        id_var.set("")

        calcular_total()
    else:
        print("Debe ingresar un ID y al menos un valor para modificar")

def consultar_datos():
    for item in tree.get_children():
        tree.delete(item)

    con = crear_base()
    cursor = con.cursor()
    sql = "SELECT * FROM gastos"
    cursor.execute(sql)
    registros = cursor.fetchall()
    con.close()

    for registro in registros:
        id_registro = registro[0]
        valor_servicio = registro[1]
        valor_importe = registro[2]
        tree.insert("", "end", text=str(id_registro), values=(valor_servicio, valor_importe))

    print("Consulta realizada: todos los datos cargados en el Treeview")

def elegir_color():
    fondo = colorchooser.askcolor(title="Colores")[1]
    aplicacion.configure(bg=fondo)
    print("eligiendo color")
    
def infoabrir():
    print ("En estos momentos no hay archivos")
    
def infoguardar():
    print ("No hay archivos para guardar")

# VISTA
label_servicio = Label(aplicacion, text="Servicio/Gasto")
label_servicio.grid(row=0, column=0)

label_importe = Label(aplicacion, text="Importe")
label_importe.grid(row=2, column=0)

label_borrar = Label(aplicacion, text="Borrar por id")
label_borrar.grid(row=7, column=0)

label_total = Label(aplicacion, text="Total: 0",bg="lightyellow", fg="black", font=("Arial", 12))
label_total.grid(row=10, column=0, columnspan=3)

entrada_servicio = Entry(aplicacion, textvariable=servicio)
entrada_servicio.grid(row=0, column=1)

entrada_importe = Entry(aplicacion, textvariable=importe)
entrada_importe.grid(row=2, column=1)

entrada_borrar = Entry(aplicacion, textvariable=id_var)
entrada_borrar.grid(row=7, column=1)

boton_i = Button(aplicacion, text="Ingresar dato", command=alta_datos)
boton_i.grid(row=3, column=1)

boton_b_id = Button(aplicacion, text="Borrar por ID", command=borrar_por_id)
boton_b_id.grid(row=6, column=1)

boton_mod = Button(aplicacion, text="Modificar dato", command=modificacion_datos)
boton_mod.grid(row=5, column=1)

boton_cons = Button(aplicacion, text="Consulta de datos", command=consultar_datos)
boton_cons.grid(row=4, column=1)

boton_b_sel = Button(aplicacion, text="Borrar selección", command=borrar_seleccion)
boton_b_sel.grid(row=9, column=1)

boton_color = Button(aplicacion, text="Cambio de color", command=elegir_color)
boton_color.grid(row=5, column=3)

tree = ttk.Treeview(aplicacion)
tree["columns"] = ("col1", "col2")
tree.column("#0", width=50, minwidth=50, anchor=W)
tree.column("col1", width=150, minwidth=150, anchor="center")
tree.column("col2", width=100, minwidth=100, anchor="center")

tree.heading("#0", text="Id")
tree.heading("col1", text="Servicio/Gasto")
tree.heading("col2", text="Importe")

tree.grid(column=0, row=8, columnspan=3)

# VISTA
barramenu = Menu(aplicacion)

menu_archivo = Menu(barramenu, tearoff=0)
menu_archivo.add_command(label="Abrir", command=infoabrir)
menu_archivo.add_command(label="Guardar", command=infoguardar)
menu_archivo.add_separator()
menu_archivo.add_command(label="Salir", command=aplicacion.quit)

barramenu.add_cascade(label="Archivo", menu=menu_archivo)
aplicacion.config(menu=barramenu)



aplicacion.mainloop()