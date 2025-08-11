from PySide6.QtWidgets import QMainWindow, QLabel
from ui.ui_main import Ui_MainWindow
from controllers.categories_controller import CategoriesWidget
from controllers.products_controller import ProductsWidget
from controllers.sales_controller import SalesWidget
from pathlib import Path
from ui.dialogos.terminos_dialogo import TermsDialog

def absPath(file):
    return str(Path(file).parent.resolve() / file)


class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.setWindowTitle('Mi Tienda')
        
        self.categories_widget = CategoriesWidget()
        self.stackedWidget.insertWidget(0, self.categories_widget)
        self.stackedWidget.setCurrentIndex(0)
        
        home_page = QLabel('Home Page')
        products_page = ProductsWidget()
        ventas_page = SalesWidget()

        self.stackedWidget.insertWidget(1, home_page)
        self.stackedWidget.insertWidget(2, products_page)
        self.stackedWidget.insertWidget(3, ventas_page)
    

        self.actionSalir.triggered.connect(self.close)
        self.actionCategorias.triggered.connect(self.show_categories_page)
        self.actionProductos.triggered.connect(self.show_products_page)
        self.actionAgregar_venta.triggered.connect(self.show_ventas_add_page)

        self.actionAyuda.triggered.connect(self.show_terms_dialog)

    def show_terms_dialog(self):

        dialog = TermsDialog()
        if dialog.exec():
            print("Términos aceptados")
        else:
            print("Términos no aceptados")

    def show_categories_page(self):
        self.stackedWidget.setCurrentIndex(0)

    def show_products_page(self):
        self.stackedWidget.setCurrentIndex(2)

    def show_home_page(self):
        self.stackedWidget.setCurrentIndex(2)

    def show_ventas_add_page(self):
        self.stackedWidget.setCurrentIndex(3)
        
    def show_ventas_page(self):
        self.stackedWidget.setCurrentIndex(4)
        
    