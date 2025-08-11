from PySide6.QtWidgets import QApplication
from controllers.main_controller import MainWindow
# from qt_material import apply_stylesheet

if __name__ == '__main__':
    app = QApplication([])

    try:
        with open("styles.qss", "r") as f:
            app.setStyleSheet(f.read())
    except Exception as e:
        print("Error al cargar el stylesheet:", e)

    main_window = MainWindow()
    main_window.show()
    app.exec()