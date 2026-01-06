# Gastos y servicios del hogar 🏠💰

Aplicación en **Python + Tkinter + SQLite** para gestionar los gastos y servicios del hogar.  
Permite **ingresar, consultar, modificar y borrar registros** de manera sencilla, mostrando el total acumulado en pantalla.

---

## 🚀 Funcionalidades principales
- **Alta de datos**: ingresar un servicio y su importe.
- **Validación**: 
  - El servicio solo acepta letras y espacios.
  - El importe debe ser un número válido (ejemplo: `100` o `100.50`).
- **Consulta**: ver todos los registros en un `Treeview`.
- **Modificación**: actualizar servicio o importe por ID.
- **Borrado**: eliminar registros por ID o por selección en la tabla.
- **Cálculo automático**: muestra el total de gastos acumulados.
- **Interfaz gráfica**: botones, menús y opción de cambiar el color de fondo.

---

## 🛠️ Tecnologías utilizadas
- **Python 3**
- **Tkinter** (interfaz gráfica)
- **SQLite3** (base de datos local)
- **Regex (re)** para validación de entradas

---

## 📂 Estructura del proyecto
- `app.py` → código principal de la aplicación.
- `trabajofinal.db` → base de datos SQLite generada automáticamente.

---

## ▶️ Cómo ejecutar
1. Clonar este repositorio:
   ```bash
   git clone https://github.com/rulingonzales-source/Mi-primer-app.git
