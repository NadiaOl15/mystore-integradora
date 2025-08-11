from PySide6.QtWidgets import (
    QApplication, QDialog, QVBoxLayout, QLabel, QTextEdit,
    QCheckBox, QPushButton, QHBoxLayout, QMessageBox
)
from PySide6.QtCore import Qt

class TermsDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Términos y Condiciones")
        self.setMinimumSize(400, 300)

        layout = QVBoxLayout()

        # Título
        title = QLabel("Por favor, lee y acepta nuestras políticas de privacidad:")
        title.setStyleSheet("font-weight: bold; font-size: 14px;")
        layout.addWidget(title)

        # Área de texto con los términos
        self.terms_text = QTextEdit()
        self.terms_text.setReadOnly(True)
        self.terms_text.setHtml("""
            <div style="font-family: Arial, sans-serif; font-size: 14px; line-height: 1.6;">
                <h2>Política de Privacidad”</h2>
                <p>Aplicación de Venta “Sweet Bloom"</p>
                <p>Basada en la Ley Federal de Protección de Datos Personales en Posesión de los Particulares (DOF 20-03-2025)</p>

                <section>
                    <h3>CAPÍTULO I – DISPOSICIONES GENERALES</h3>
                    <article>
                    <p><strong>Artículo 1.</strong>La presente política de privacidad es de orden público y observancia obligatoria para la aplicación de venta de dulces tradicionales y saludables en el estado de Tlaxcala, y tiene por objeto garantizar la protección de los datos personales en posesión de la empresa desarrolladora y administradora de dicha aplicación, con el fin de regular su tratamiento legítimo, controlado e informado, para asegurar la privacidad y el derecho a la autodeterminación informativa de los usuarios registrados.

                    </p>
                    <p>Quedan exceptuados del cumplimiento de esta política:</p>
                    <ul>
                        <li>El tratamiento de datos realizado exclusivamente para fines personales y sin propósito de divulgación o explotación comercial.</li>
                        <li>Cualquier recolección de datos que no permita identificar al usuario directa o indirectamente.</li>
                    </ul>

                    <p><strong>Artículo 2. Definiciones:</strong></p>
                    <p>Para efectos de esta política se entenderá por:</p>
                    <ul>
                        <li>I. Aviso de privacidad: Documento físico, electrónico o digital que informa al usuario sobre la recolección, uso y protección de sus datos personales.</li>
                        <li>II. Datos personales: Cualquier información relacionada con una persona física identificada o identificable, como nombre, teléfono, correo electrónico o dirección dentro del estado de Tlaxcala.</li>
                        <li>III. Datos personales sensibles: Dado que la aplicación no requiere datos sensibles como creencias religiosas, salud o preferencias sexuales, estos no serán recabados bajo ninguna circunstancia.</li>
                        <li>IV. Tratamiento: Cualquier acción de recolección, uso, almacenamiento, modificación, bloqueo o eliminación de datos personales.</li>
                        <li>V. Responsable: Persona física o moral que administra la aplicación y decide sobre el tratamiento de los datos personales.</li>
                        <li>VI. Titular: Usuario que proporciona voluntariamente sus datos personales.</li>
                        <li>VII. Derechos ARCO: Derechos de Acceso, Rectificación, Cancelación y Oposición reconocidos al titular.</li>
                        <li>VIII. Bloqueo: Conservación temporal de los datos personales una vez cumplida su finalidad, con el único fin de determinar responsabilidades.</li>
                        <li>IX. Disociación: Procedimiento por el cual los datos no pueden asociarse al titular.</li>
                        <li>X. Transferencia: No aplica a esta app, ya que no se transfieren datos fuera de la entidad ni a terceros sin consentimiento expreso.</li>
                        <li>XI. Consentimiento: Manifestación libre e informada del titular para el tratamiento de sus datos.</li>
                    </ul>

                    <p><strong>Artículo 3.</strong>El ejercicio de los derechos de esta política tendrá como límite la protección del orden, la seguridad, la salud pública, y los derechos de terceros.</p>
                    
                    <p><strong>Artículo 4.</strong>En caso de ausencia de disposiciones específicas, se aplicarán supletoriamente las normas del Código Federal de Procedimientos Civiles y la Ley Federal de Procedimiento Administrativo.</p>
                    </article>
                </section>

                <section>
                    <h3>CAPÍTULO II – PRINCIPIOS DE PROTECCIÓN DE DATOS PERSONALES</h3>
                    <article>
                    <p><strong>Artículo 5.</strong></p>
                    <p>El tratamiento de datos personales deberá regirse por los principios de:</p>
                    <ul>
                        <li>Licitud: Tratamiento conforme a la ley.</li>
                        <li>Consentimiento: Expreso o tácito.</li>
                        <li>Finalidad: Datos recabados solo para el correcto funcionamiento de la app (registro, contacto, historial de pedidos, pagos).</li>
                        <li>Proporcionalidad: Solo se solicitarán datos estrictamente necesarios.</li>
                        <li>Responsabilidad: La app garantizará el cumplimiento de esta política.</li>
                    </ul>

                    <p><strong>Artículo 6.</strong></p>
                    <p>El responsable no podrá obtener datos por medios engañosos o fraudulentos. El usuario confiará en que los datos proporcionados serán utilizados conforme al aviso de privacidad.</p>
                    
                    <p><strong>Artículo 7.</strong></p>
                    <p>El consentimiento puede ser:</p>
                    <ul>
                        <li>Expreso: Cuando el usuario acepta los términos al registrarse o al usar funcionalidades como compras.</li>
                        <li>Tácito: Cuando el usuario no se opone después de conocer el aviso de privacidad.</li>
                        <li>Revocable: El titular podrá retirar su consentimiento en cualquier momento.</li>
                    </ul>

                    <p><strong>Artículo 8.</strong></p>
                    <p>La app no recabará datos personales sensibles bajo ningún supuesto.</p>
                                
                    <p><strong>Artículo 9.</strong></p>
                    <p>No se requiere consentimiento cuando:</p>
                    <ul>
                        <li>Se requiera cumplir con una relación contractual (registro, entrega local, facturación).</li>
                        <li>Los datos se utilicen de forma disociada con fines estadísticos.</li>
                    </ul>

                    <p><strong>Artículo 10.</strong></p>
                    <p>Los datos deberán mantenerse exactos y actualizados. Una vez que cumplan su finalidad, se eliminarán conforme a los plazos establecidos.</p>
                    </article>
                </section>

                <section>
                    <h3>CAPÍTULO III – DERECHOS DE LOS TITULARES DE LOS DATOS PERSONALES</h3>
                    <article>
                    <p><strong>Artículo 11.</strong></p>
                    <P>Todo usuario (titular) tendrá derecho a ejercer sus Derechos ARCO: Acceso, Rectificación, Cancelación y Oposición respecto a sus datos personales, en cualquier momento.</p>
                    
                    <p><strong>Artículo 12.</strong></p>
                    <p>El derecho de acceso permite al usuario conocer qué datos personales se encuentran en posesión de la aplicación, así como el tratamiento que se les da.</p>
                    
                    <p><strong>Artículo 13.</strong></p>
                    <p>El usuario podrá solicitar la rectificación de sus datos si son inexactos, incompletos o no actualizados. Deberá proporcionar la documentación que acredite la modificación solicitada.</p>
                    
                    <p><strong>Artículo 14.</strong></p>
                    <p>El derecho de cancelación permite al usuario solicitar que sus datos sean eliminados de las bases de datos de la app, siempre que no exista una obligación legal para conservarlos.</p>
                    
                    <p><strong>Artículo 15.</strong></p>
                    <p>El derecho de oposición podrá ejercerse cuando el usuario tenga una causa legítima para evitar el tratamiento de sus datos, incluso cuando este sea lícito.</p>
                                
                    <p><strong>Artículo 16.</strong></p>
                    <p>La app deberá comunicar al usuario cualquier rectificación o cancelación solicitada, y si los datos fueron compartidos con terceros, también deberá notificárseles.</p>
                    </article>
                </section>

                <section>
                    <h3>CAPÍTULO IV – EJERCICIO DE LOS DERECHOS ARCO</h3>
                    <article>
                    <p><strong>Artículo 17.</strong></p>
                    <p>Los derechos ARCO podrán ser ejercidos por el usuario o su representante legal, a través de los medios habilitados dentro de la aplicación o mediante el correo electrónico de contacto.</p>
                                
                    <p><strong>Artículo 18.</strong></p>
                    <p>La solicitud deberá contener:</p>
                                
                    <ul>
                        <li>Nombre del titular y medio de contacto.</li>
                        <li>Identificación oficial o documentos que acrediten la representación.</li>
                        <li>Descripción clara de los datos sobre los que se desea ejercer algún derecho.</li>
                        <li>Cualquier otro dato que facilite su localización.</li>
                    </ul>

                    <p><strong>Artículo 19.</strong></p> 
                    <p>En caso de solicitud de rectificación, el usuario deberá indicar qué datos desea corregir y presentar la documentación correspondiente que respalde la solicitud.</p>
                                
                    <p><strong>Artículo 20.</strong></p> 
                    <p>El responsable tendrá un plazo máximo de 20 días hábiles para responder la solicitud y, en caso de ser procedente, deberá hacerla efectiva dentro de los 15 días siguientes.</p>
                                
                    <p><strong>Artículo 21.</strong></p> 
                    <p>El ejercicio de los derechos ARCO será gratuito. Sólo podrán cobrarse los gastos de envío, reproducción u otros costos justificados, salvo que el usuario proporcione sus propios medios electrónicos para obtener la información.</p>
                    </article>
                </section>
            </div>
        """)
            
        layout.addWidget(self.terms_text)

        # Checkbox de aceptación
        self.accept_checkbox = QCheckBox("Acepto los términos y condiciones")
        layout.addWidget(self.accept_checkbox)

        # Estilo para el checkbox
        self.accept_checkbox.setStyleSheet("""
            QCheckBox {
            font-size: 13px;
            font-family: Arial, sans-serif;
            }
            QCheckBox::indicator {
            border: 2px solid #b3d9ce;
            width: 15px;
            height: 15px;
            }
            QCheckBox::indicator:checked {
            background-color: #dde7dc;
            border: 2px solid #b3d9ce;
            }
        """)

        # Botones
        button_layout = QHBoxLayout()
        self.continue_button = QPushButton("Continuar")
        self.cancel_button = QPushButton("Cancelar")
        button_layout.addWidget(self.continue_button)
        button_layout.addWidget(self.cancel_button)
        layout.addLayout(button_layout)

        self.setLayout(layout)

        # Conexiones
        self.continue_button.clicked.connect(self.check_acceptance)
        self.cancel_button.clicked.connect(self.reject)

    def check_acceptance(self):
        if self.accept_checkbox.isChecked():
            QMessageBox.information(self, "Aceptado", "Gracias por aceptar los términos.")
            self.accept()
        else:
            QMessageBox.warning(self, "Advertencia", "Debes aceptar los términos para continuar.")
