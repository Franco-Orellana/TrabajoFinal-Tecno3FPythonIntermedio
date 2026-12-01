import customtkinter as ctk
from tkinter import messagebox
from frontend.services.sale_service import SaleService
from frontend.services.customer_service import CustomerService
from frontend.services.product_service import ProductService
from frontend.config import COLORS
import datetime

class SaleView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=3)
        self.grid_rowconfigure(0, weight=1)

        self.cart_items = []
        self.customers_data = {}
        self.products_data = {} 
        self.cliente_elegido = None
        self.producto_elegido = None
        self.cantidad_elegida = None
        self.lista_productos = []


        # Columna Izquierda: Generar Venta
        self.checkout_frame = ctk.CTkFrame(self, corner_radius=10)
        self.checkout_frame.grid(row=0, column=0, padx=15, pady=15, sticky="nsew")

        ctk.CTkLabel(self.checkout_frame, text="Nueva Venta", font=ctk.CTkFont(size=18, weight="bold")).pack(padx=20, pady=(15, 15))


        # Frame contenedor de campo y botón de busqueda de email
        
        #self.cb_customers = ctk.CTkComboBox(self.checkout_frame, values=["Cargando..."])
        #self.cb_customers.pack(padx=20, pady=8, fill="x")

        self.customers_frame = ctk.CTkFrame(self.checkout_frame)
        self.customers_frame.pack(expand=True, fill="x", padx=20, pady=(0,0))
        self.customers_frame.grid_columnconfigure(0, weight=4)
        self.customers_frame.grid_columnconfigure(1, weight=1)

        
        self.entry_customers = ctk.CTkEntry(self.customers_frame, placeholder_text="Email del cliente...")
        self.entry_customers.grid(row=0,column=0, sticky="nsew", pady=0)

        btn_customers = ctk.CTkButton(self.customers_frame, text="Buscar", width=80, command=self.buscar_cliente)
        btn_customers.grid(row=0,column=1, sticky="nsew", padx=(20,0), pady=0)


        self.estado_busqueda = ctk.CTkLabel(self.checkout_frame, text="Sin cliente seleccionado.", anchor="w", text_color=COLORS['muted_text'])
        self.estado_busqueda.pack(padx=20, pady=0, fill="x")

        # Frame contenedor de campo y botón de busqueda de producto

        #self.cb_products = ctk.CTkComboBox(self.checkout_frame, values=["Cargando..."])
        #self.cb_products.pack(padx=20, pady=8, fill="x")

        self.products_frame = ctk.CTkFrame(self.checkout_frame)
        self.products_frame.pack(expand=True, fill="x", padx=20, pady=8)
        self.products_frame.grid_columnconfigure(0, weight=4)
        self.products_frame.grid_columnconfigure(1, weight=1)
        

        self.entry_products = ctk.CTkEntry(self.products_frame, placeholder_text="Buscar producto (ej. mesa)...")
        self.entry_products.grid(row=0,column=0, sticky="nsew")

        btn_products = ctk.CTkButton(self.products_frame, text="Buscar", width=80, command=self.buscar_producto)
        btn_products.grid(row=0,column=1, sticky="nsew", padx=(20,0)) 


        # Label de campo de productos
        #self.products_disp = ctk.CTkLabel(self.checkout_frame, text="Busque un producto.", anchor="w", text_color=COLORS['muted_text']) 
        self.products_disp = ctk.CTkLabel(self.checkout_frame, text="Sin producto seleccionado.", anchor="w", text_color=COLORS['muted_text']) 
        self.products_disp.pack(padx=20, pady=0, fill="x")


        # Frame contenedor de lista de productos disponibles
        # Contenedor de la lista 
        self.products_list_frame = ctk.CTkFrame(
            self.checkout_frame,
            height=90,
            width=340
        )
        self.products_list_frame.pack(padx=20, fill="x", expand=True)
        self.products_list_frame.pack_propagate(False)


        # Contenedor scroollable para mejor visibilidad
        self.products_list_scroll = ctk.CTkScrollableFrame(
            self.products_list_frame
        ) 

        # Crear elementos
        self.entry_cantidad = ctk.CTkEntry(self.checkout_frame, placeholder_text="Cantidad")
        self.entry_cantidad.pack(padx=20, pady=8, fill="x")

        btn_add = ctk.CTkButton(self.checkout_frame, text="Agregar al Carrito", command=self.agregar_producto_carrito, fg_color=COLORS["info"])
        btn_add.pack(padx=20, pady=8, fill="x")

        """
        self.cart_box = ctk.CTkTextbox(self.checkout_frame, height=120)
        self.cart_box.pack(padx=20, pady=8, fill="x")
        """

        # Frame contenedor de lista de productos agregados al carrito
        # Contenedor de la lista 
        self.productos_carrito_frame = ctk.CTkFrame(
            self.checkout_frame,
            height=90,
            width=340
        )
        self.productos_carrito_frame.pack(padx=20, fill="x", expand=True)
        self.productos_carrito_frame.pack_propagate(False)


        # Contenedor scroollable para mejor visibilidad
        self.productos_lista_carrito_scroll = ctk.CTkScrollableFrame(
            self.productos_carrito_frame
        ) 
    

        self.lbl_total = ctk.CTkLabel(self.checkout_frame, text="Total: $0.00", font=ctk.CTkFont(size=16, weight="bold"))
        self.lbl_total.pack(padx=20, pady=8)

        btn_process = ctk.CTkButton(self.checkout_frame, text="Confirmar Venta", command=self.procesar_compra, fg_color=COLORS["success"])
        btn_process.pack(padx=20, pady=(5, 15), fill="x")

        # Columna Derecha: Historial y Detalles
        self.history_frame = ctk.CTkFrame(self, corner_radius=10)
        self.history_frame.grid(row=0, column=1, padx=(0, 15), pady=15, sticky="nsew")

        ctk.CTkLabel(self.history_frame, text="Registro de Ventas", font=ctk.CTkFont(size=20, weight="bold")).pack(anchor="w", padx=15, pady=15)
        
        self.history_frame_scroll = ctk.CTkScrollableFrame(self.history_frame)
        self.history_frame_scroll.pack(fill="both", expand=True, padx=15, pady=(0, 15))

        self.cargar_historial_ventas()

        """
        self.load_dropdowns()
        self.load_sales_history()
        """


    def buscar_cliente(self):

        email = self.entry_customers.get().strip()

        if email == "" or email.isdigit():
            messagebox.showerror("Error", "Para buscar un cliente mediante email, debe ingresar un texto.")
            self.estado_busqueda.configure(text="Sin cliente seleccionado.", text_color=COLORS['muted_text']) 
            self.cliente_elegido = None
                
        else:
            resultado = CustomerService.busqueda_cliente(email)
            
            if not resultado:
                self.estado_busqueda.configure(text="✗ Cliente inexistente.", text_color=COLORS['status_err'])
                self.cliente_elegido = None 

            else:
                self.estado_busqueda.configure(text=f"✓ Cliente: #{resultado['id']} {resultado['name']} ({resultado['phone']})", text_color=COLORS['status_ok'])
                self.cliente_elegido = resultado


    def buscar_producto(self):

        producto = self.entry_products.get().strip()

        if producto == "" or producto.isdigit():
            messagebox.showerror("Error", "Para buscar un producto debe ingresar un texto.")
            self.products_disp.configure(text="Sin producto seleccionado.", text_color=COLORS['muted_text']) 
            
            if self.products_list_scroll.winfo_exists(): 
                    
                for i in self.products_list_scroll.winfo_children():
    
                    i.destroy()  

            self.products_list_scroll.pack_forget()
            self.producto_elegido = None
               
        else:
            productos_encontrados = ProductService.busqueda_producto(producto)

            if not productos_encontrados:
                self.products_disp.configure(text="✗ Producto inexistente.", text_color=COLORS['status_err']) 

                if self.products_list_scroll.winfo_exists(): 
                        
                    for i in self.products_list_scroll.winfo_children():
        
                        i.destroy()  

                self.products_list_scroll.pack_forget()
                self.producto_elegido = None

            else: 
                self.products_disp.configure(text=f"Se encontraron {len(productos_encontrados)} productos. Elegí uno:", text_color=COLORS['primary']) 
                self.products_list_scroll.pack(fill="x", expand=True)

                self.generar_lista_productos(productos_encontrados)


    def seleccionar(self, producto, botones):
 
        self.producto_elegido = producto

        for nombre, boton in botones.items():
            if nombre == producto:
                boton.configure(
                    fg_color="#1F6AA5",
                    hover_color="#144870"
                )
            else:
                boton.configure(
                    fg_color="#333333",
                    hover_color="#444444"
                )
    
        self.products_disp.configure(text=f"✓ Seleccionado: #{self.producto_elegido['id']} {self.producto_elegido['name']} | ${self.producto_elegido['price']:.2f} (Stock: {self.producto_elegido['stock']})")
        self.entry_cantidad.delete(0, "end")


    def generar_lista_productos(self, productos): 

        botones = {}

        if self.products_list_scroll.winfo_exists(): 
        
            for i in self.products_list_scroll.winfo_children():

                i.destroy()  
        
        for p in productos:

            boton = ctk.CTkButton(
                self.products_list_scroll,
                text=f"#{p['id']} {p['name']} (${p['price']:.2f}) [Stock: {p['stock']}]",
                height=30, 
                fg_color="#333333",
                hover_color="#444444",
                command=lambda e=p: self.seleccionar(e, botones)
            )

            boton.pack(fill="x", pady=4)

            botones[p['name']] = boton


    def agregar_producto_carrito(self):
    
        self.cantidad_elegida = self.entry_cantidad.get().strip()

        
        if self.cliente_elegido and self.producto_elegido and self.cantidad_elegida and self.cantidad_elegida.isdigit():

            if int(self.cantidad_elegida) > (self.producto_elegido['stock'] - sum(int(x[2]) for x in self.lista_productos if x[1] == self.producto_elegido)):
            
                messagebox.showinfo("Atención", "La cantidad elegida supera el stock disponible.")

            else:

                messagebox.showinfo(
                    "Producto añadido al carrito.", 
                    f"Producto: {self.producto_elegido['name']}\nCantidad: {self.cantidad_elegida}"
                ) 

                self.lista_productos.append((self.cliente_elegido, self.producto_elegido, self.cantidad_elegida))

                self.generar_lista_productos_carrito(self.lista_productos)
                self.actualizar_total()

        else:

            messagebox.showerror("ERROR", "Debe revisar los datos ingresados.") 
    
        """
        selected_prod = self.cb_products.get()
        qty_str = self.txt_qty.get().strip()


        if selected_prod not in self.products_data or not qty_str.isdigit():
            messagebox.showwarning("Atención", "Seleccioná un producto y una cantidad válida")
            return

        qty = int(qty_str)
        if qty <= 0:
            return

        prod_info = self.products_data[selected_prod]
        subtotal = prod_info["price"] * qty
        self.cart_items.append({"product_id": prod_info["id"], "name": prod_info["name"], "quantity": qty, "price": prod_info["price"], "subtotal": subtotal})

        self.update_cart_display()
        self.txt_qty.delete(0, "end")
        """

    def generar_lista_productos_carrito(self, productos): 
    
        self.productos_lista_carrito_scroll.pack(fill="x", expand=True)

        
        for i in self.productos_lista_carrito_scroll.winfo_children():

            i.destroy()  

        
        for p in productos:

            label = ctk.CTkLabel(
                self.productos_lista_carrito_scroll,
                text=f"{p[1]['name']} - ${p[1]['price']:.2f} x {p[2]} = ${(p[1]['price'] * int(p[2])):.2f}",
                height=30, 
                fg_color="#333333",
            )

            label.pack(fill="x", pady=4)


    def actualizar_total(self):

        total = 0.0

        for p in self.lista_productos:

            total += p[1]['price'] * int(p[2]) 

        self.lbl_total.configure(text=f"Total: ${total:.2f}")


    def procesar_compra(self):

        if len(self.lista_productos) == 0:

            messagebox.showerror(
                "ERROR", 
                "Debe seleccionar un cliente y al menos agregar un producto al carrito para seguir con esta operación."
            )

        else:

            id_customers = self.lista_productos[0][0]['id']

            items_payload = [
                {
                    "product_id": item[1]["id"],
                    "quantity": int(item[2])
                }
                for item in self.lista_productos
            ]
            
            ok, err = SaleService.create_sale(id_customers, items_payload)
            if not ok:
                messagebox.showerror("Error", err)
                return

            messagebox.showinfo(
                "Información",
                "Compra realizada correctamente."
            )

            self.reiniciar_componentes()
            self.cargar_historial_ventas()


    def cargar_historial_ventas(self):

        sales, _ = SaleService.get_all()
        if not sales:
            return


        self.history_frame_scroll.pack(fill="both", expand=True, padx=15, pady=(0, 15))


        for pedido in sales:

            frame = ctk.CTkFrame(
                self.history_frame_scroll,
                fg_color="#333333"
            )
            frame.pack(fill="x", expand=True, pady=(0, 6), padx=5)

            # Datos generales del pedido
            fecha = datetime.datetime.strptime(
                pedido["date"], "%Y-%m-%d %H:%M:%S"
            ).strftime("%d/%m/%Y %H:%M:%S")

            label_cliente = ctk.CTkLabel(
                frame,
                text=f"Venta #{pedido['id']} | Cliente: {pedido['customer_name']} | Fecha: {fecha} | Total: ${pedido['total']}",
                font=ctk.CTkFont(size=14, weight="bold")
            )
            label_cliente.pack(fill="x", expand=True, padx=5, pady=5)

            # Detalles de los productos
            texto_detalles = " | ".join(
                f"{i['product_name']} (x{i['quantity']} a ${i['unit_price']})"
                for i in pedido["items"]
            )

            label_detalle = ctk.CTkLabel(
                frame,
                text=f"Detalle: {texto_detalles}"
            )
            label_detalle.pack(fill="x", expand=True)


    def reiniciar_componentes(self):

        self.entry_customers.delete(0, "end")
        self.estado_busqueda.configure(text="Sin cliente seleccionado.", text_color=COLORS['muted_text']) 
        self.cliente_elegido = None

        self.entry_products.delete(0, "end")
        self.products_disp.configure(text="Sin producto seleccionado.", text_color=COLORS['muted_text']) 
        self.producto_elegido = None

        for scroll in (self.products_list_scroll, self.productos_lista_carrito_scroll, self.history_frame_scroll):
            
            for widget in scroll.winfo_children():
            
                widget.destroy()

            scroll.pack_forget()

        self.entry_cantidad.delete(0, "end")
        
        self.lbl_total.configure(text="Total: $0.00")

        self.lista_productos.clear()


    """
    def load_dropdowns(self):
        # 1. Cargar Clientes
        customers, err = CustomerService.get_all()
        if customers:
            self.customers_data = {f"#{c['id']} - {c['name']}": c["id"] for c in customers}
            self.cb_customers.configure(values=list(self.customers_data.keys()))
            self.cb_customers.set(list(self.customers_data.keys())[0])
        else:
            self.customers_data = {}
            self.cb_customers.configure(values=["Sin clientes registrados"])
            self.cb_customers.set("Sin clientes registrados")

        # 2. Cargar Productos
        prods, err = ProductService.get_all()
        if prods:
            self.products_data = {
                f"#{p['id']} {p['name']} (${p['price']})": {
                    "id": p["id"], 
                    "price": p["price"], 
                    "name": p["name"]
                } for p in prods
            }
            self.cb_products.configure(values=list(self.products_data.keys()))
            self.cb_products.set(list(self.products_data.keys())[0])
        else:
            self.products_data = {}
            self.cb_products.configure(values=["Sin stock / productos"])
            self.cb_products.set("Sin stock / productos")
    

    def update_cart_display(self):
        self.cart_box.delete("1.0", "end")
        total = 0.0
        for item in self.cart_items:
            self.cart_box.insert("end", f"{item['name']} x{item['quantity']} = ${item['subtotal']:.2f}\n")
            total += item["subtotal"]
        self.lbl_total.configure(text=f"Total: ${total:.2f}")

    def process_sale(self):
        selected_cust = self.cb_customers.get()
        if selected_cust not in self.customers_data or not self.cart_items:
            messagebox.showwarning("Atención", "Debe seleccionar un cliente y tener productos en el carrito")
            return

        customer_id = self.customers_data[selected_cust]
        items_payload = [{"product_id": i["product_id"], "quantity": i["quantity"]} for i in self.cart_items]

        ok, err = SaleService.create_sale(customer_id, items_payload)
        if not ok:
            messagebox.showerror("Error", err)
            return

        messagebox.showinfo("Éxito", "Venta procesada con éxito")
        self.cart_items.clear()
        self.update_cart_display()
        self.load_dropdowns()
        self.load_sales_history()

    def load_sales_history(self):
        for w in self.scroll.winfo_children():
            w.destroy()

        sales, _ = SaleService.get_all()
        if not sales:
            return

        for s in sales:
            card = ctk.CTkFrame(self.scroll, corner_radius=8, fg_color=COLORS["bg_card"])
            card.pack(fill="x", padx=5, pady=5)

            ctk.CTkLabel(card, text=f"Venta #{s['id']} | Cliente: {s['customer_name']} | Fecha: {s['date']} | Total: ${s['total']:.2f}", font=ctk.CTkFont(size=13, weight="bold")).pack(anchor="w", padx=10, pady=(8, 4))

            details_text = " | ".join([f"{item['product_name']} (x{item['quantity']} a ${item['unit_price']:.2f})" for item in s["items"]])
            ctk.CTkLabel(card, text=f"Detalle: {details_text}", text_color=COLORS["muted_text"], font=ctk.CTkFont(size=12)).pack(anchor="w", padx=10, pady=(0, 8))

    def refresh(self):
        #Actualiza todos los datos de la vista al enfocarla.
        self.load_dropdowns()
        self.load_sales_history()
    """