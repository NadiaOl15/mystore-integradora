from PySide6.QtWidgets import QWidget, QTableWidgetItem
from datetime import datetime
from PySide6.QtCore import Qt, Signal

from db import manager

from ui.ui_sales_widget import Ui_Sales_Form
from ui.ui_search_product import Ui_AddProductForm
from PySide6.QtWidgets import QMessageBox

class SearchProductWidget(QWidget, Ui_AddProductForm):

    product_object = Signal(object)

    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.products = []
        self.product_id = None

## Personaliza tabla con encabezados y ancho de las columnas
        headers = ["ID", "Nombre", "Descripción", "Precio Unitaria"]
        self.products_table.setColumnCount(len(headers))
        self.products_table.setHorizontalHeaderLabels(headers)
        
        self.products_table.setColumnWidth(0, 50)   # ID
        self.products_table.setColumnWidth(1, 150)  # Nombre
        self.products_table.setColumnWidth(2, 250)  # Descripción
        self.products_table.setColumnWidth(3, 70)   # Stock
        self.products_table.setColumnWidth(4, 90)   # Precio
        self.products_table.setColumnWidth(5, 120)  # Categoría

        categories = manager.fetch_all('SELECT * FROM categories')
        for category in categories:
            self.categories_combo.addItem(category['category'], category['id'])

        self.id_line_edit.returnPressed.connect(self.get_products_by_id)
        self.categories_combo.currentIndexChanged.connect(self.get_products_by_category)
        self.name_line_edit.returnPressed.connect(self.get_products_by_name)

        self.products_table.doubleClicked.connect(self.get_data_row)
        self.add_product_sale_button.clicked.connect(self.send_product)

    def send_product(self):
        product = {
            'id': self.product_id,
            'name': self.name_product_line.text(),
            'description': self.description_product_line.text(),
            'price': self.price_product_spin.value(),
            'cantity': self.cantity_product_spin.value()
        }

        self.product_object.emit(product)
        self.close()

    def get_data_row(self):
        selected_row = self.products_table.currentRow()
        self.product_id = self.products_table.item(selected_row, 0).text()
        name = self.products_table.item(selected_row, 1).text()
        description = self.products_table.item(selected_row, 2).text()
        price = self.products_table.item(selected_row, 3).text()
        self.name_product_line.setText(name)
        self.description_product_line.setText(description)
        self.price_product_spin.setValue(float(price))
        self.cantity_product_spin.setValue(0)

    def load_products(self):
        self.products_table.setRowCount(len(self.products))
        for row_idx, product in enumerate(self.products):
            self.products_table.setItem(row_idx, 0, QTableWidgetItem(str(product['id'])))
            self.products_table.setItem(row_idx, 1, QTableWidgetItem(product['name']))
            self.products_table.setItem(row_idx, 2, QTableWidgetItem(product['description']))
            self.products_table.setItem(row_idx, 3, QTableWidgetItem(str(product['price'])))

    def get_products_by_id(self):
        sql = 'SELECT * FROM products WHERE id = :id'
        self.products = manager.fetch_all(sql, {'id': self.id_line_edit.text()})
        self.load_products()

    def get_products_by_category(self):
        sql = 'SELECT * FROM products WHERE category_id = :category_id'
        values = {
            'category_id': self.categories_combo.currentData(Qt.UserRole)
        }
        self.products = manager.fetch_all(sql, values)
        self.load_products()

    def get_products_by_name(self):
        sql = 'SELECT * FROM products WHERE name LIKE :name'
        values = {
            'name': f"%{self.name_line_edit.text()}%"
        }
        self.products = manager.fetch_all(sql,values)
        self.load_products()
        

class SalesWidget(QWidget, Ui_Sales_Form):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.products = []

## Personaliza tabla con encabezados y ancho de las columnas
        headers = ["ID", "Producto", "Descripción", "Cantidad", "Precio Unitaria", "Subtotal"]
        self.detail_scale_table.setColumnCount(len(headers))
        self.detail_scale_table.setHorizontalHeaderLabels(headers)
        
        self.detail_scale_table.setColumnWidth(0, 50)   # ID
        self.detail_scale_table.setColumnWidth(1, 150)  # Nombre
        self.detail_scale_table.setColumnWidth(2, 250)  # Descripción
        self.detail_scale_table.setColumnWidth(3, 70)   # Stock
        self.detail_scale_table.setColumnWidth(4, 90)   # Precio
        self.detail_scale_table.setColumnWidth(5, 120)  # Categoría

        self.Date_label.setText(str(datetime.now()))

        employees = manager.fetch_all('SELECT id, nombre FROM empleado') 
        for employee in employees:
            self.Employees_combo.addItem(employee ['nombre'], employee ['id'])

        self.subwindow = None
        
        self.add_product_button.clicked.connect(self.show_search_product_form)
        self.save_sale_button.clicked.connect(self.save_sale)

    def show_search_product_form(self):
        self.subwindow = SearchProductWidget()
        self.subwindow.product_object.connect(self.receive_product)
        self.subwindow.show()

    def receive_product(self, product):
        self.products.append(product)
        self.load_products()
           
    def load_products(self):
        self.detail_scale_table.setRowCount(len(self.products))
        total = 0
        for row_idx, product in enumerate(self.products):
            self.detail_scale_table.setItem(row_idx, 0, QTableWidgetItem(str(product['id'])))
            self.detail_scale_table.setItem(row_idx, 1, QTableWidgetItem(product['name']))
            self.detail_scale_table.setItem(row_idx, 2, QTableWidgetItem(product['description']))
            self.detail_scale_table.setItem(row_idx, 3, QTableWidgetItem(str(product['cantity'])))
            self.detail_scale_table.setItem(row_idx, 4, QTableWidgetItem(str(product['price'])))

            subtotal = product['cantity'] * product['price']
            total += subtotal
            self.detail_scale_table.setItem(row_idx, 5, QTableWidgetItem(str(subtotal)))

        self.Total_line_edit.setText(str(total))

    def save_sale(self):
        employee_id = self.Employees_combo.currentData(Qt.UserRole)
        date = datetime.now()
        sql = 'INSERT INTO venta (id_empleado, fecha, total) VALUES (:employee_id, :date, :total)'
        values = {
            'employee_id': employee_id,
            'date': date,
            'total': float(self.Total_line_edit.text())
        }

        manager.execute_query(sql, values)
        sale_id = manager.fetch_one('SELECT id FROM venta ORDER BY id DESC LIMIT 1')['id']
        for product in self.products:
            sql = 'INSERT INTO detalle_venta (id_venta, id_producto, cantidad, precio_unitario) VALUES (:sale_id, :product_id, :cantity, :price)'
            values = {
                'sale_id': sale_id,
                'product_id': product['id'],
                'cantity': product['cantity'],
                'price': product['price'],
            }

            manager.execute_query(sql, values)

            self.products = []
            self.load_products()
            self.Total_line_edit.setText('0')
        QMessageBox.information(self, "Venta Guardada", "La venta se ha guardado correctamente.")