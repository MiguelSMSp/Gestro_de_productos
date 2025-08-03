from tkinter import ttk
from tkinter import *
import sqlite3
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base




Base = declarative_base()

class Producto(Base):
    __tablename__='Productos'
    id = Column(Integer, primary_key=True)
    nombre = Column(String(50), nullable=False)
    precio = Column (Integer, nullable=False)
    categoria = Column(String(50), nullable=False)
    stock = Column(Integer)

engine = create_engine ('sqlite:///gestorproductos.db')
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)


class VentanaPrincipal:

    db='database/gestorproductos.db'

    def __init__(self, root):
        self.ventana = root
        self.ventana.title('Tu gestor de productos')
        self.ventana.resizable(1,1)
        self.ventana.wm_iconbitmap('recursos/camion.ico')

        style = ttk.Style()
        style.theme_use('clam')  # Seleccionamos un tema más moderno
        style.configure('Custom.TLabel', font=('Arial', 11))
        style.configure('Custom.TButton', font=('Arial', 11), background='#D3D3D3', foreground='black')
        style.map('Custom.TButton', background=[('active', '#A9A9A9')])


        #creamos el contenedor principal
        frame = LabelFrame(self.ventana, text="Introducir producto", labelanchor='n')
        frame.grid(row=0, column=0, columnspan=4, pady=20)


        #Label nombre
        self.etiqueta_nombre = Label(frame, text='Nombre: ', font=('MV Boli',11,'bold'))
        self.etiqueta_nombre.grid(row=1, column=0, sticky=W)
        #Entry nombre (donde escribiremos el nombre del producto)
        self.nombre = Entry(frame) #la caja de texto
        self.nombre.focus()
        self.nombre.grid(row=1, column=1, sticky=E+W)

        # Label categoria
        self.etiqueta_categoria = Label(frame, text='Categoria: ', font=('MV Boli', 11, 'bold'))
        self.etiqueta_categoria.grid(row=1, column=2, sticky=W)

        #Label categoria
        self.etiqueta_categoria = Label(frame, text='Categoria: ', font=('MV Boli',11,'bold'))
        self.etiqueta_categoria.grid (row=1, column=2, sticky=W)
        #Entry categoria
        self.categoria = Entry (frame)
        self.categoria.grid(row=1, column=3, sticky=E+W)

        #Label precio
        self.etiqueta_precio = Label(frame, text="Precio €: ", font=('MV Boli',11,'bold'))
        self.etiqueta_precio.grid (row=2, column=0, sticky=W)
        #Entry precio
        self.precio = Entry(frame)
        self.precio.grid(row=2, column=1, sticky=E+W)

        #Label stock
        self.etiqueta_stock = Label(frame, text="Stock: ", font=('MV Boli',11,'bold'))
        self.etiqueta_stock.grid(row=2, column=2, sticky=W)
        #Entry stock
        self.stock = Entry(frame)
        self.stock.grid(row=2, column=3, sticky=E+W)

        # Radiobuttons para categoria
        self.categoria_var = StringVar()
        self.categoria_var.set("Electronics")  # Valor por defecto
        self.rb_categoria1 = Radiobutton(frame, text="Electronica", variable=self.categoria_var, value="Electronica",command=self.filtrar_categoria)
        self.rb_categoria1.grid(row=1, column=4, sticky=W)
        self.rb_categoria2 = Radiobutton(frame, text="Informatica", variable=self.categoria_var, value="Informatica",command=self.filtrar_categoria)
        self.rb_categoria2.grid(row=2, column=4, sticky=W)
        self.rb_categoria3 = Radiobutton(frame, text="Juguetes", variable=self.categoria_var, value="Juguetes",command=self.filtrar_categoria)
        self.rb_categoria3.grid(row=3, column=4, sticky=W)
        self.rb_categoria4 = Radiobutton(frame, text="Hogar", variable=self.categoria_var, value="Hogar",command=self.filtrar_categoria)
        self.rb_categoria4.grid(row=1, column=5, sticky=W)
        self.rb_categoria5 = Radiobutton(frame, text="Oficina", variable=self.categoria_var, value="Oficina",command=self.filtrar_categoria)
        self.rb_categoria5.grid(row=2, column=5, sticky=W)
        self.rb_categoria5 = Radiobutton(frame, text="Alimentacion", variable=self.categoria_var, value="Alimentacion",command=self.filtrar_categoria)
        self.rb_categoria5.grid(row=3, column=5, sticky=W)

        #Boton guardar
        style = ttk.Style()
        style.configure('Custom.TButton', font=('MV Boli', 11))

        self.boton_guardar = ttk.Button (frame, text="Añadir producto", style='Custom.TButton', command=self.add_producto)
        self.boton_guardar.grid(row=4, column=0, pady=10, sticky=W+E)

        # Mensaje
        self.mensaje = Label( text='', fg='red')
        self.mensaje.grid(row=3, column=0, columnspan=4, sticky=W + E)

        #boton borrar filtro
        self.boton_borrar_filtro = ttk.Button(frame, text="Borrar Filtro", style='Custom.TButton',command=self.borrar_filtro)
        self.boton_borrar_filtro.grid(row=4, column=5,columnspan=2, sticky=W)

        # Estilo personalizado para la tabla
        style = ttk.Style()
        style.configure("mystyle.Treeview", highlightthickness=0, bd=0, font=('MV Boli',11))  # Se modifica la fuente de la tabla
        style.configure("mystyle.Treeview.Heading", font=('MV Boli', 13, 'bold'))  # Se modifica la fuente de las cabeceras
        style.layout("mystyle.Treeview", [('mystyle.Treeview.treearea', {'sticky':'nswe'})])  # Eliminamos los bordes
        # Estructura de la tabla
        self.tabla = ttk.Treeview(self.ventana, height=100, columns=('Precio', 'Categoria', 'Stock'),style="mystyle.Treeview")
        self.tabla.grid(row=4, column=0, columnspan=4, sticky=NSEW)
        self.tabla.heading('#0', text='Nombre', anchor=CENTER)
        self.tabla.heading('#1', text='Precio €', anchor=CENTER)
        self.tabla.heading('#2', text='Categoria', anchor=CENTER)
        self.tabla.heading('#3', text='Stock', anchor=CENTER)


        self.tabla.column('#0', width=150, anchor='w')
        self.tabla.column('#1', width=100, anchor='center')
        self.tabla.column('#2', width=150, anchor='center')
        self.tabla.column('#3', width=100, anchor='e')


        #botones Eliminar y Editar
        self.ventana.grid_rowconfigure(5, weight=1)
        self.ventana.grid_columnconfigure(0, weight=1)
        self.ventana.grid_columnconfigure(1, weight=1)

        self.boton_eliminar = ttk.Button(text='ELIMINAR', command = self.del_producto)
        self.boton_eliminar.grid(row=5, column=0, sticky=W+E)
        self.boton_editar = ttk.Button(text='EDITAR', command=self.edit_producto)
        self.boton_editar.grid(row=5, column=1, sticky=W+E)

        self.ventana.grid_rowconfigure(4, weight=1)
        self.ventana.grid_rowconfigure(5, weight=0)

        # para que la ventana cuando se haga grande su contenido tambien
        self.ventana.grid_rowconfigure(4, weight=1)
        self.ventana.grid_columnconfigure(0, weight=1)

        # Creamos una barra de desplazamiento vertical
        scrollbar = Scrollbar(self.ventana)
        scrollbar.grid(row=4, column=4, rowspan=1, sticky='ns')  # Posición y alineación

        # Establecemos que la barra de desplazamiento controle el Treeview
        self.tabla.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.tabla.yview)

        self.get_productos()

    def db_consulta(self, consulta, parametros =()):
        with sqlite3.connect(self.db) as connection: #conexion con la base de datos
            cursor = connection.cursor() #generamos cursor para poder operar en la base de datos
            resultado = cursor.execute(consulta, parametros)
            connection.commit()
        return resultado

    #Creamos un metodo que devuelva un listado de todos los productos en la DB
    def get_productos(self):
        registros_tabla = self.tabla.get_children()
        for fila in registros_tabla:
            self.tabla.delete(fila)

        query = "SELECT * FROM Productos ORDER BY nombre DESC"
        registros = self.db_consulta(query)
        for fila in registros:
            print(fila)
            self.tabla.insert("", 0, text=fila[1], values=fila[2:5])

    def filtrar_categoria(self):
        categoria = self.categoria_var.get().lower()
        query = "SELECT * FROM Productos WHERE LOWER(categoria) = ? ORDER BY nombre DESC"
        registros = self.db_consulta(query, (categoria,))
        self.filtrar_lista_productos(registros)
    def validacion_nombre(self):
        nombre_valido = len(self.nombre.get().strip()) != 0
        print(f"Validación nombre ({self.nombre.get()}): {nombre_valido}")
        return nombre_valido

    def validacion_categoria(self):
        categoria_valido = len(self.categoria.get().strip()) != 0
        print(f"Validación categoría ({self.categoria.get()}): {categoria_valido}")
        return categoria_valido

    def validacion_precio(self):
        precio_valido = len(self.precio.get().strip()) != 0
        print(f"Validación precio ({self.precio.get()}): {precio_valido}")
        return precio_valido

    def validacion_stock(self):
        stock_valido = len(self.stock.get().strip()) != 0
        print(f"Validación stock ({self.stock.get()}): {stock_valido}")
        return stock_valido

    def add_producto(self):

        if self.validacion_nombre() and self.validacion_categoria() and self.validacion_precio() and self.validacion_stock():
            query = "INSERT INTO Productos (nombre, categoria, precio, stock) VALUES (?, ?, ?, ?)"
            parametros = (self.nombre.get(), self.categoria.get(), self.precio.get(), self.stock.get())
            self.db_consulta(query, parametros)
            print("Datos guardados")
            self.mensaje["text"] = "{} guardado con éxito".format(self.nombre.get())
            self.nombre.delete(0, END)
            self.precio.delete(0, END)
            self.categoria.delete(0, END)
            self.stock.delete(0, END)
        else:
            print("Todos los campos son obligatorios")
            self.mensaje["text"] = "Todos los campos son obligatorios"

        self.get_productos()


    def del_producto(self):
        self.mensaje['text']=''
        nombre = self.tabla.item(self.tabla.selection())["text"]
        query = "DELETE FROM Productos WHERE nombre = ?"
        self.db_consulta(query, (nombre,))  # cuando hay un elemento en una tupla hay que poner una coma ","
        self.mensaje["text"] = "Producto eliminado"
        self.get_productos()  # aparte de eliminarlo, actualice nuestra lista

    def edit_producto(self):
        print("Editar producto")
        self.mensaje["text"] = " "

        old_nombre = self.tabla.item(self.tabla.selection())["text"]
        old_categoria = self.tabla.item(self.tabla.selection())['values'][1]
        old_precio = self.tabla.item(self.tabla.selection())["values"][0]
        old_stock = self.tabla.item(self.tabla.selection())['values'][2]


        self.ventana_editar = Toplevel()  # crea una nueva ventana
        self.ventana_editar.title("Editar producto")
        self.ventana_editar.resizable(1, 1)
        self.ventana_editar.wm_iconbitmap("recursos/camion.ico")

        titulo = Label(self.ventana_editar, text="Editar producto", font=("MV Boli", 50, "bold"))
        titulo.grid(row=0, column=0)

        frame_ep = LabelFrame(self.ventana_editar, text="Editar el siguiente producto")
        frame_ep.grid(row=1, column=0, columnspan=20, pady=20)

        # Label Nombre antiguo
        self.etiqueta_nombre_antiguo = Label(frame_ep, text="Nombre antiguo: ", font=('MV Boli',11,'bold'))
        self.etiqueta_nombre_antiguo.grid(row=2, column=0)
        # Entry nombre antiguo
        self.input_nombre_antiguo = Entry(frame_ep, textvariable=StringVar(self.ventana_editar, value=old_nombre),state="readonly", font=('MV Boli',11,'bold'))
        self.input_nombre_antiguo.grid(row=2, column=1)

        # Label nombre nuevo
        self.etiqueta_nombre_nuevo = Label(frame_ep, text="Nombre nuevo: ", font=('MV Boli',11,'bold'))
        self.etiqueta_nombre_nuevo.grid(row=3, column=0)
        # Entry nombre nuevo
        self.input_nombre_nuevo = Entry(frame_ep, font=('MV Boli',11,'bold'))
        self.input_nombre_nuevo.grid(row=3, column=1)

        ##############################

        # Label categoria antigua
        self.etiqueta_categoria_antigua = Label(frame_ep, text="Categoria antigua: ", font=('MV Boli',11,'bold'))
        self.etiqueta_categoria_antigua.grid(row=4, column=0)
        # Entry categoria antigua
        self.input_categoria_antigua = Entry(frame_ep, textvariable=StringVar(self.ventana_editar, value=old_categoria),state="readonly", font=('MV Boli',11,'bold'))
        self.input_categoria_antigua.grid(row=4, column=1)

        # Label categoria nueva
        self.etiqueta_categoria_nueva = Label(frame_ep, text="Categoria nueva: ", font=('MV Boli',11,'bold'))
        self.etiqueta_categoria_nueva.grid(row=5, column=0)
        # Entry categoria nueva
        self.input_categoria_nueva = Entry(frame_ep, font=('MV Boli',11,'bold'))
        self.input_categoria_nueva.grid(row=5, column=1)

        ################################

        # Label precio antiguo
        self.etiqueta_precio_antiguo = Label(frame_ep, text="Precio antiguo: ", font=('MV Boli', 11, 'bold'))
        self.etiqueta_precio_antiguo.grid(row=6, column=0)
        # Entry precio antiguo
        self.input_precio_antiguo = Entry(frame_ep, textvariable=StringVar(self.ventana_editar, value=old_precio),state="readonly", font=('MV Boli', 11, 'bold'))
        self.input_precio_antiguo.grid(row=6, column=1)

        # Label precio nuevo
        self.etiqueta_precio_nuevo = Label(frame_ep, text="Precio nuevo: ", font=('MV Boli', 11, 'bold'))
        self.etiqueta_precio_nuevo.grid(row=7, column=0)
        # Entry precio nuevo
        self.input_precio_nuevo = Entry(frame_ep, font=('MV Boli', 11, 'bold'))
        self.input_precio_nuevo.grid(row=7, column=1)

        #################################

        # Label stock antiguo
        self.etiqueta_stock_antiguo = Label(frame_ep, text="Stock antiguo: ", font=('MV Boli', 11, 'bold'))
        self.etiqueta_stock_antiguo.grid(row=8, column=0)
        # Entry stock antiguo
        self.input_stock_antiguo = Entry(frame_ep, textvariable=StringVar(self.ventana_editar, value=old_stock),state="readonly", font=('MV Boli', 11, 'bold'))
        self.input_stock_antiguo.grid(row=8, column=1)

        # Label stock nuevo
        self.etiqueta_stock_nuevo = Label(frame_ep, text="Stock nuevo: ", font=('MV Boli', 11, 'bold'))
        self.etiqueta_stock_nuevo.grid(row=9, column=0)
        # Entry stock nuevo
        self.input_stock_nuevo = Entry(frame_ep, font=('MV Boli', 11, 'bold'))
        self.input_stock_nuevo.grid(row=9, column=1)



        self.boton_actualizar = ttk.Button(frame_ep, text="Actualizar producto",command=lambda: self.actualizar_productos(self.input_nombre_nuevo.get(),
                                                                                     self.input_nombre_antiguo.get(),
                                                                                     self.input_categoria_nueva.get(),
                                                                                     self.input_categoria_antigua.get(),
                                                                                     self.input_precio_nuevo.get(),
                                                                                     self.input_precio_antiguo.get(),
                                                                                     self.input_stock_nuevo.get(),
                                                                                     self.input_stock_antiguo.get()))
        self.boton_actualizar.grid(row=10, columnspan=2, sticky=W + E)

    def actualizar_productos(self, nuevo_nombre, antiguo_nombre, nueva_categoria, antigua_categoria, nuevo_precio, antiguo_precio, nuevo_stock, antiguo_stock):
        if not nuevo_nombre:
            nuevo_nombre = antiguo_nombre
        if not nueva_categoria:
            nueva_categoria = antigua_categoria
        if not nuevo_precio:
            nuevo_precio = antiguo_precio
        if not nuevo_stock:
            nuevo_stock = antiguo_stock

        query = "UPDATE Productos SET nombre = ?, categoria = ?, precio = ?, stock = ? WHERE nombre = ? AND categoria = ? AND precio = ? AND stock = ?"
        parametros=(nuevo_nombre, nueva_categoria, nuevo_precio, nuevo_stock, antiguo_nombre, antigua_categoria, antiguo_precio, antiguo_stock)
        self.db_consulta(query, parametros)
        self.ventana_editar.destroy()
        self.mensaje["text"] = "Producto actualizado"
        self.get_productos()

    def filtrar_lista_productos(self, registros):
        registros_tabla = self.tabla.get_children()
        for fila in registros_tabla:
            self.tabla.delete(fila)

        for fila in registros:
            self.tabla.insert("", 0, text=fila[1], values=fila[2:5])

    def borrar_filtro(self):
        self.categoria_var.set("")  # Restablecer el valor de la variable de categoría
        self.get_productos()  # Mostrar toda la lista de productos nuevamente

if __name__ == '__main__':
    root = Tk() #ventana principal
    app = VentanaPrincipal(root) #damos el control a la clase ventana de la ventana root
    root.mainloop()