import sys 
import os
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QPushButton, QDialog, QLineEdit, 
                             QComboBox, QFormLayout, QMessageBox, QFrame, QScrollArea,
                             QSpinBox, QDoubleSpinBox, QStackedWidget)
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QFont, QIcon, QPixmap, QIntValidator
from database import db
from models import Partner, TypePartner, Sales, Product, TypeProduct, ProductTypeCoefficient, TypeMaterial
from sqlalchemy.orm import joinedload
import logging
from datetime import datetime

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Стили для приложения согласно требованиям
STYLES = {
    "main_window": """
        QMainWindow {
            background-color: white; /* Основной фон - белый */
            font-family: 'Segoe UI';
        }
    """,
    
    "secondary_background": """
        background-color: #F4E8D3; /* Дополнительный фон - бежевый */
    """,
    
    "app_title_label": """
        QLabel {
            font-family: 'Segoe UI';
            font-size: 22px;
            font-weight: bold;
            color: #333333;
        }
    """,
    
    "list_header_label": """
        QLabel {
            font-family: 'Segoe UI';
            font-size: 22px; /* БОЛЬШЕ */
            font-weight: bold; /* ЖИРНЫЙ */
            color: #333333;
            padding: 15px 0; /* БОЛЬШЕ отступы */
            qproperty-alignment: AlignCenter; /* ПО ЦЕНТРУ */
            margin-bottom: 15px;
        }
    """,
    
    "card_frame": """
        QFrame {
            background-color: #F4E8D3; /* БЕЖЕВЫЙ ФОН ДЛЯ КАРТОЧЕК */
            border: none; /* БЕЗ РАМКИ */
            border-radius: 0px; /* БЕЗ СКРУГЛЕННЫХ УГЛОВ */
            padding: 15px;
            margin: 0; /* БЕЗ ВНЕШНИХ ОТСТУПОВ */
        }
        QFrame:hover {
            background-color: #F0E4CC; /* МЕНЬШЕ ИЗМЕНЕНИЙ ПРИ НАВЕДЕНИИ */
        }
    """,
    
    "selected_card_frame": """
        QFrame {
            background-color: #F0E4CC; /* Немного темнее при выборе */
            border: none; /* БЕЗ РАМКИ */
            border-radius: 0px; /* БЕЗ СКРУГЛЕННЫХ УГЛОВ */
            padding: 15px;
            margin: 0; /* БЕЗ ВНЕШНИХ ОТСТУПОВ */
        }
    """,
    
    "type_label": """
        QLabel {
            font-family: 'Segoe UI';
            font-size: 12px;
            font-weight: bold;
            color: #666666;
            background-color: #E0D6C0;
            border-radius: 4px;
            padding: 4px 10px;
            margin-right: 8px;
        }
    """,
    
    "company_name_label": """
        QLabel {
            font-family: 'Segoe UI';
            font-size: 16px;
            font-weight: 600;
            color: #333333;
            margin: 10px 0 5px 0;
        }
    """,
    
    "info_label": """
        QLabel {
            font-family: 'Segoe UI';
            font-size: 13px;
            color: #555555;
            margin: 3px 0;
            padding-left: 2px;
        }
    """,
    
    "rating_label": """
        QLabel {
            font-family: 'Segoe UI';
            font-size: 14px;
            font-weight: bold;
            color: #333333;
            margin-top: 10px;
            padding-left: 2px;
        }
    """,
    
    "button_primary": """
        QPushButton {
            background-color: #67BA80;
            color: white;
            border: none;
            border-radius: 4px;
            padding: 6px 12px;
            font-family: 'Segoe UI';
            font-size: 13px;
            font-weight: 600;
            min-width: 80px;
            min-height: 32px;
            margin: 2px;
        }
        QPushButton:hover {
            background-color: #5AA870;
        }
        QPushButton:pressed {
            background-color: #4D9760;
        }
        QPushButton:disabled {
            background-color: #CCCCCC;
            color: #888888;
        }
    """,
    
    "button_secondary": """
        QPushButton {
            background-color: white;
            color: #333333;
            border: 2px solid #67BA80;
            border-radius: 4px;
            padding: 6px 12px;
            font-family: 'Segoe UI';
            font-size: 13px;
            font-weight: 600;
            min-width: 80px;
            min-height: 32px;
            margin: 2px;
        }
        QPushButton:hover {
            background-color: #F8F9F9;
        }
        QPushButton:pressed {
            background-color: #F0F0F0;
        }
        QPushButton:disabled {
            background-color: white;
            color: #CCCCCC;
            border-color: #CCCCCC;
        }
    """,
    
    "calculator_button": """
        QPushButton {
            background-color: #67BA80;
            color: white;
            border: none;
            border-radius: 6px;
            padding: 10px 20px;
            font-family: 'Segoe UI';
            font-size: 14px;
            font-weight: 600;
            min-width: 180px;
            min-height: 40px;
            margin-top: 15px;
            margin-bottom: 10px;
        }
        QPushButton:hover {
            background-color: #5AA870;
        }
        QPushButton:pressed {
            background-color: #4D9760;
        }
    """,
    
    "input_style": """
        QLineEdit, QComboBox, QSpinBox, QDoubleSpinBox {
            border: 1px solid #CCCCCC;
            border-radius: 4px;
            padding: 6px 10px;
            background-color: white;
            font-family: 'Segoe UI';
            font-size: 13px;
            color: #333333;
            min-height: 32px;
        }
        QLineEdit:focus, QComboBox:focus, QSpinBox:focus, QDoubleSpinBox:focus {
            border: 2px solid #67BA80;
            outline: none;
        }
        QLineEdit::placeholder {
            color: #999999;
        }
        QComboBox QAbstractItemView {
            font-family: 'Segoe UI';
            font-size: 13px;
            color: #333333;
            background-color: white;
            selection-background-color: #67BA80;
            selection-color: white;
            border: 1px solid #CCCCCC;
        }
    """,
    
    "form_label": """
        QLabel {
            font-family: 'Segoe UI';
            font-size: 13px;
            font-weight: 600;
            color: #333333;
            min-width: 120px;
        }
    """,
    
    "dialog_style": """
        QDialog {
            background-color: white;
            font-family: 'Segoe UI';
        }
        QLabel {
            color: #333333;
        }
    """,
    
    "messagebox_style": """
        QMessageBox {
            background-color: white;
            font-family: 'Segoe UI';
        }
        QMessageBox QLabel {
            color: #333333;
            font-family: 'Segoe UI';
            font-size: 13px;
        }
        QMessageBox QPushButton {
            background-color: #67BA80;
            color: white;
            border: none;
            border-radius: 4px;
            padding: 6px 12px;
            font-family: 'Segoe UI';
            font-size: 13px;
            font-weight: 600;
            min-width: 70px;
            min-height: 32px;
        }
        QMessageBox QPushButton:hover {
            background-color: #5AA870;
        }
        QMessageBox QPushButton:pressed {
            background-color: #4D9760;
        }
    """,
    
    "scroll_area": """
        QScrollArea {
            border: none;
            background-color: white; /* Белый фон области прокрутки */
        }
        QScrollBar:vertical {
            border: none;
            background: #F0F0F0;
            width: 10px;
            border-radius: 5px;
        }
        QScrollBar::handle:vertical {
            background: #D6DBDF;
            border-radius: 5px;
            min-height: 20px;
        }
        QScrollBar::handle:vertical:hover {
            background: #A6ACAF;
        }
    """
}

def setup_messagebox():
    """Настройка стилей для всех диалоговых окон"""
    app = QApplication.instance()
    if app:
        app.setStyleSheet(STYLES["messagebox_style"])

class PartnerCard(QFrame):
    """Карточка партнера"""
    def __init__(self, partner_data, parent=None):
        super().__init__(parent)
        self.partner_data = partner_data
        self.parent_widget = parent
        self.setup_ui()
        
    def setup_ui(self):
        """Настройка интерфейса карточки"""
        self.setStyleSheet(STYLES["card_frame"])
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        
        layout = QVBoxLayout(self)
        layout.setSpacing(8)
        layout.setContentsMargins(15, 15, 15, 15)
        
        # Верхняя строка: Тип партнера
        top_layout = QHBoxLayout()
        
        # Тип партнера (ЗАО, ООО и т.д.)
        type_label = QLabel(self.partner_data["type"])
        type_label.setStyleSheet(STYLES["type_label"])
        top_layout.addWidget(type_label)
        
        top_layout.addStretch()
        layout.addLayout(top_layout)
        
        # Наименование компании (крупно, как в макете)
        name_label = QLabel(self.partner_data["name"])
        name_label.setStyleSheet(STYLES["company_name_label"])
        name_label.setWordWrap(True)
        layout.addWidget(name_label)
        
        # Директор
        if self.partner_data["director"]:
            director_label = QLabel(f"Директор: {self.partner_data['director']}")
            director_label.setStyleSheet(STYLES["info_label"])
            layout.addWidget(director_label)
        
        # Телефон
        if self.partner_data["phone"]:
            phone_label = QLabel(f"Телефон: {self.format_phone(self.partner_data['phone'])}")
            phone_label.setStyleSheet(STYLES["info_label"])
            layout.addWidget(phone_label)
        
        # Рейтинг
        rating_layout = QHBoxLayout()
        rating_layout.addStretch()
        
        rating_text = QLabel("Рейтинг:")
        rating_text.setStyleSheet(STYLES["info_label"])
        rating_layout.addWidget(rating_text)
        
        rating_value = QLabel(str(self.partner_data["rating"]))
        rating_value.setStyleSheet(STYLES["rating_label"])
        rating_value.setMargin(3)
        rating_layout.addWidget(rating_value)
        
        layout.addLayout(rating_layout)
        
    def format_phone(self, phone):
        """Форматирование номера телефона"""
        phone_str = str(phone)
        if len(phone_str) >= 10:
            # Формат: +7 XXX XXX-XX-XX
            return f"+7 {phone_str[-10:-7]} {phone_str[-7:-4]}-{phone_str[-4:-2]}-{phone_str[-2:]}"
        return phone_str
        
    def mousePressEvent(self, event):
        """Обработка клика по карточке"""
        if event.button() == Qt.MouseButton.LeftButton:
            self.parent_widget.select_partner(self.partner_data["id"])

class PartnersListWidget(QWidget):
    """Главное окно со списком партнеров"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.main_window = parent
        self.selected_partner_id = None
        self.partner_cards = []
        self.setup_ui()
        QTimer.singleShot(100, self.load_partners)
        
    def setup_ui(self):
        """Настройка интерфейса главного окна"""
        self.setStyleSheet("background-color: white;")
        
        main_layout = QVBoxLayout(self)
        main_layout.setSpacing(10)
        main_layout.setContentsMargins(15, 15, 15, 15)
        
        # Верхняя панель с логотипом и названием приложения
        header_layout = QHBoxLayout()
        
        # Логотип
        self.logo_label = QLabel()
        self.logo_label.setFixedSize(40, 40)
        self.load_logo()
        header_layout.addWidget(self.logo_label)
        
        # Название приложения
        app_title = QLabel("Мастер пол")
        app_title.setStyleSheet(STYLES["app_title_label"])
        header_layout.addWidget(app_title)
        
        header_layout.addStretch()
        main_layout.addLayout(header_layout)
        
        # Кнопки управления
        buttons_layout = QHBoxLayout()
        buttons_layout.setSpacing(8)
        buttons_layout.setContentsMargins(0, 0, 0, 10)
        
        self.add_btn = QPushButton("Добавить")
        self.add_btn.setStyleSheet(STYLES["button_primary"])
        self.add_btn.clicked.connect(self.add_partner)
        buttons_layout.addWidget(self.add_btn)
        
        self.edit_btn = QPushButton("Изменить")
        self.edit_btn.setStyleSheet(STYLES["button_secondary"])
        self.edit_btn.clicked.connect(self.edit_partner)
        self.edit_btn.setEnabled(False)
        buttons_layout.addWidget(self.edit_btn)
        
        self.delete_btn = QPushButton("Удалить")
        self.delete_btn.setStyleSheet(STYLES["button_secondary"])
        self.delete_btn.clicked.connect(self.delete_partner)
        self.delete_btn.setEnabled(False)
        buttons_layout.addWidget(self.delete_btn)
        
        self.history_btn = QPushButton("История")
        self.history_btn.setStyleSheet(STYLES["button_secondary"])
        self.history_btn.clicked.connect(self.view_history)
        self.history_btn.setEnabled(False)
        buttons_layout.addWidget(self.history_btn)
        
        buttons_layout.addStretch()
        main_layout.addLayout(buttons_layout)
        
        # Заголовок "Список партнеров" - БОЛЬШОЙ, ЖИРНЫЙ, ПО ЦЕНТРУ
        list_header = QLabel("Список партнеров")
        list_header.setStyleSheet(STYLES["list_header_label"])
        main_layout.addWidget(list_header)
        
        # Область с карточками партнеров
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setStyleSheet(STYLES["scroll_area"])
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        
        self.scroll_content = QWidget()
        self.scroll_layout = QVBoxLayout(self.scroll_content)
        self.scroll_layout.setSpacing(0)  # Убрал отступы между карточками
        self.scroll_layout.setContentsMargins(0, 0, 0, 0)  # Убрал внутренние отступы
        
        scroll_area.setWidget(self.scroll_content)
        main_layout.addWidget(scroll_area, 1)
        
        # Кнопка "Расчет материалов"
        self.calc_btn = QPushButton("Расчет материалов")
        self.calc_btn.setStyleSheet(STYLES["calculator_button"])
        self.calc_btn.clicked.connect(self.show_calculator)
        main_layout.addWidget(self.calc_btn, 0, Qt.AlignmentFlag.AlignCenter)
    
    def load_logo(self):
        """Загрузка логотипа из ресурсов"""
        try:
            logo_paths = ["resources/logo.png", "logo.png", "../logo.png"]
            for path in logo_paths:
                if os.path.exists(path):
                    pixmap = QPixmap(path)
                    if not pixmap.isNull():
                        scaled_pixmap = pixmap.scaled(40, 40, 
                                                    Qt.AspectRatioMode.KeepAspectRatio,
                                                    Qt.TransformationMode.SmoothTransformation)
                        self.logo_label.setPixmap(scaled_pixmap)
                        self.logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
                        return
            
            self.logo_label.setText("MP")
            self.logo_label.setStyleSheet("""
                font-family: 'Segoe UI';
                font-size: 16px;
                font-weight: bold;
                color: #67BA80;
                background-color: #F4E8D3;
                border-radius: 20px;
                qproperty-alignment: AlignCenter;
            """)
            
        except Exception as e:
            logger.error(f"Ошибка загрузки логотипа: {e}")
    
    def load_partners(self):
        """Загрузка партнеров из БД"""
        try:
            # Очищаем старые карточки
            for card in self.partner_cards:
                card.deleteLater()
            self.partner_cards = []
            
            # Очищаем layout
            while self.scroll_layout.count():
                item = self.scroll_layout.takeAt(0)
                if item.widget():
                    item.widget().deleteLater()
            
            session = db.get_session()
            
            try:
                partners = session.query(Partner).options(
                    joinedload(Partner.type_partner)
                ).order_by(Partner.Company_Name).all()
                
                logger.info(f"Найдено {len(partners)} партнеров")
                
                if not partners:
                    no_data_label = QLabel("Нет данных о партнерах")
                    no_data_label.setStyleSheet("""
                        font-family: 'Segoe UI';
                        font-size: 14px;
                        color: #666666;
                        text-align: center;
                        padding: 40px;
                        background-color: #F4E8D3;
                        border: none;
                    """)
                    no_data_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
                    self.scroll_layout.addWidget(no_data_label)
                    return
                
                for partner in partners:
                    try:
                        discount = db.calculate_partner_discount(partner.ID_Partner)
                        
                        partner_data = {
                            "id": partner.ID_Partner,
                            "type": partner.type_partner.Name if partner.type_partner else "Не указан",
                            "name": partner.Company_Name or "Не указано",
                            "director": partner.Director_Name or "",
                            "phone": partner.Phone or "",
                            "rating": partner.Rating or 0,
                            "discount": discount
                        }
                        
                        card = PartnerCard(partner_data, self)
                        card.setObjectName(f"partner_{partner.ID_Partner}")
                        self.scroll_layout.addWidget(card)
                        self.partner_cards.append(card)
                        
                    except Exception as e:
                        logger.error(f"Ошибка обработки партнера {partner.ID_Partner}: {e}")
                        continue
                
                self.scroll_layout.addStretch()
                
            finally:
                session.close()
                
        except Exception as e:
            logger.error(f"Ошибка загрузки партнеров: {e}", exc_info=True)
            error_label = QLabel(f"Ошибка загрузки данных: {str(e)}")
            error_label.setStyleSheet("""
                font-family: 'Segoe UI';
                font-size: 14px;
                color: #E74C3C;
                text-align: center;
                padding: 40px;
                background-color: #F4E8D3;
                border: none;
            """)
            error_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            self.scroll_layout.addWidget(error_label)
    
    def select_partner(self, partner_id):
        """Выбор партнера"""
        for card in self.partner_cards:
            card.setStyleSheet(STYLES["card_frame"])
        
        self.selected_partner_id = partner_id
        
        selected_card = self.findChild(QFrame, f"partner_{partner_id}")
        if selected_card:
            selected_card.setStyleSheet(STYLES["selected_card_frame"])
        
        self.edit_btn.setEnabled(True)
        self.delete_btn.setEnabled(True)
        self.history_btn.setEnabled(True)
        
        logger.info(f"Выбран партнер ID: {partner_id}")
    
    def add_partner(self):
        """Добавление нового партнера"""
        try:
            dialog = PartnerEditDialog(self)
            if dialog.exec() == QDialog.DialogCode.Accepted:
                self.load_partners()
        except Exception as e:
            logger.error(f"Ошибка открытия диалога: {e}")
            QMessageBox.critical(self, "Ошибка", f"Не удалось открыть форму: {str(e)}")
    
    def edit_partner(self):
        """Редактирование партнера"""
        if not self.selected_partner_id:
            QMessageBox.warning(self, "Внимание", "Выберите партнера для редактирования")
            return
        
        try:
            dialog = PartnerEditDialog(self, self.selected_partner_id)
            if dialog.exec() == QDialog.DialogCode.Accepted:
                self.load_partners()
                self.selected_partner_id = None
                self.edit_btn.setEnabled(False)
                self.delete_btn.setEnabled(False)
                self.history_btn.setEnabled(False)
        except Exception as e:
            logger.error(f"Ошибка открытия диалога: {e}")
            QMessageBox.critical(self, "Ошибка", f"Не удалось открыть форму: {str(e)}")
    
    def delete_partner(self):
        """Удаление партнера"""
        if not self.selected_partner_id:
            return
        
        confirm_dialog = QMessageBox(self)
        confirm_dialog.setWindowTitle("Подтверждение удаления")
        confirm_dialog.setText("Вы уверены, что хотите удалить выбранного партнера?")
        confirm_dialog.setIcon(QMessageBox.Icon.Question)
        confirm_dialog.setStyleSheet(STYLES["messagebox_style"])
        
        yes_button = confirm_dialog.addButton("Да", QMessageBox.ButtonRole.YesRole)
        yes_button.setStyleSheet(STYLES["button_primary"])
        
        no_button = confirm_dialog.addButton("Нет", QMessageBox.ButtonRole.NoRole)
        no_button.setStyleSheet(STYLES["button_secondary"])
        
        confirm_dialog.exec()
        
        if confirm_dialog.clickedButton() == yes_button:
            try:
                session = db.get_session()
                try:
                    partner = session.get(Partner, self.selected_partner_id)
                    if partner:
                        session.delete(partner)
                        session.commit()
                        
                        success_dialog = QMessageBox(self)
                        success_dialog.setWindowTitle("Успешно")
                        success_dialog.setText("Партнер удален")
                        success_dialog.setIcon(QMessageBox.Icon.Information)
                        success_dialog.setStyleSheet(STYLES["messagebox_style"])
                        
                        ok_button = success_dialog.addButton("OK", QMessageBox.ButtonRole.AcceptRole)
                        ok_button.setStyleSheet(STYLES["button_primary"])
                        success_dialog.exec()
                        
                        self.load_partners()
                        self.selected_partner_id = None
                        self.edit_btn.setEnabled(False)
                        self.delete_btn.setEnabled(False)
                        self.history_btn.setEnabled(False)
                finally:
                    session.close()
            except Exception as e:
                logger.error(f"Ошибка удаления: {e}")
                error_dialog = QMessageBox(self)
                error_dialog.setWindowTitle("Ошибка")
                error_dialog.setText(f"Не удалось удалить партнера: {str(e)}")
                error_dialog.setIcon(QMessageBox.Icon.Critical)
                error_dialog.setStyleSheet(STYLES["messagebox_style"])
                
                ok_button = error_dialog.addButton("OK", QMessageBox.ButtonRole.AcceptRole)
                ok_button.setStyleSheet(STYLES["button_primary"])
                error_dialog.exec()
    
    def view_history(self):
        """Просмотр истории продаж"""
        if self.selected_partner_id:
            self.main_window.show_sales_history(self.selected_partner_id)
        else:
            QMessageBox.warning(self, "Внимание", "Выберите партнера для просмотра истории")
    
    def show_calculator(self):
        """Открытие калькулятора материалов"""
        try:
            self.main_window.show_calculator()
        except Exception as e:
            logger.error(f"Ошибка открытия калькулятора: {e}")
            QMessageBox.critical(self, "Ошибка", f"Не удалось открыть калькулятор: {str(e)}")

class PartnerEditDialog(QDialog):
    """Диалог добавления/редактирования партнера"""
    def __init__(self, parent=None, partner_id=None):
        super().__init__(parent)
        self.partner_id = partner_id
        self.setup_ui()
        self.load_data()
        
    def setup_ui(self):
        """Настройка интерфейса диалога"""
        title = "Добавление партнера" if not self.partner_id else "Редактирование партнера"
        self.setWindowTitle(title)
        self.setMinimumWidth(450)
        self.setStyleSheet(STYLES["dialog_style"])
        
        main_layout = QVBoxLayout(self)
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(20, 20, 20, 20)
        
        title_label = QLabel(title)
        title_label.setStyleSheet("""
            font-family: 'Segoe UI';
            font-size: 18px;
            font-weight: bold;
            color: #333333;
            margin-bottom: 15px;
        """)
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(title_label)
        
        form_widget = QWidget()
        form_layout = QFormLayout(form_widget)
        form_layout.setSpacing(10)
        form_layout.setContentsMargins(5, 5, 5, 5)
        form_layout.setLabelAlignment(Qt.AlignmentFlag.AlignLeft)
        
        label_style = STYLES["form_label"]
        
        self.name_input = QLineEdit()
        self.name_input.setStyleSheet(STYLES["input_style"])
        self.name_input.setPlaceholderText("Введите наименование компании")
        
        name_label = QLabel("Наименование партнера:")
        name_label.setStyleSheet(label_style)
        form_layout.addRow(name_label, self.name_input)
        
        self.type_combo = QComboBox()
        self.type_combo.setStyleSheet(STYLES["input_style"])
        
        type_label = QLabel("Тип партнера:")
        type_label.setStyleSheet(label_style)
        form_layout.addRow(type_label, self.type_combo)
        
        self.director_input = QLineEdit()
        self.director_input.setStyleSheet(STYLES["input_style"])
        self.director_input.setPlaceholderText("Введите ФИО директора")
        
        director_label = QLabel("Директор:")
        director_label.setStyleSheet(label_style)
        form_layout.addRow(director_label, self.director_input)
        
        self.phone_input = QLineEdit()
        self.phone_input.setStyleSheet(STYLES["input_style"])
        self.phone_input.setPlaceholderText("+7 (XXX) XXX-XX-XX")
        
        phone_label = QLabel("Телефон:")
        phone_label.setStyleSheet(label_style)
        form_layout.addRow(phone_label, self.phone_input)
        
        self.rating_input = QLineEdit()
        self.rating_input.setStyleSheet(STYLES["input_style"])
        self.rating_input.setValidator(QIntValidator(0, 100))
        self.rating_input.setPlaceholderText("0-100")
        
        rating_label = QLabel("Рейтинг:")
        rating_label.setStyleSheet(label_style)
        form_layout.addRow(rating_label, self.rating_input)
        
        self.email_input = QLineEdit()
        self.email_input.setStyleSheet(STYLES["input_style"])
        self.email_input.setPlaceholderText("example@company.com")
        
        email_label = QLabel("Email:")
        email_label.setStyleSheet(label_style)
        form_layout.addRow(email_label, self.email_input)
        
        self.address_input = QLineEdit()
        self.address_input.setStyleSheet(STYLES["input_style"])
        self.address_input.setPlaceholderText("Введите юридический адрес")
        
        address_label = QLabel("Адрес:")
        address_label.setStyleSheet(label_style)
        form_layout.addRow(address_label, self.address_input)
        
        main_layout.addWidget(form_widget)
        main_layout.addStretch()
        
        buttons_layout = QHBoxLayout()
        buttons_layout.setSpacing(10)
        
        self.save_btn = QPushButton("Сохранить")
        self.save_btn.setStyleSheet(STYLES["button_primary"])
        self.save_btn.clicked.connect(self.save_partner)
        self.save_btn.setFixedSize(100, 35)
        
        self.cancel_btn = QPushButton("Отмена")
        self.cancel_btn.setStyleSheet(STYLES["button_secondary"])
        self.cancel_btn.clicked.connect(self.reject)
        self.cancel_btn.setFixedSize(100, 35)
        
        buttons_layout.addStretch()
        buttons_layout.addWidget(self.save_btn)
        buttons_layout.addWidget(self.cancel_btn)
        
        main_layout.addLayout(buttons_layout)
    
    def load_data(self):
        """Загрузка данных для редактирования"""
        try:
            session = db.get_session()
            
            try:
                types = session.query(TypePartner).all()
                self.type_combo.clear()
                self.type_combo.addItem("-- Выберите тип --", None)
                for type_item in types:
                    self.type_combo.addItem(type_item.Name, type_item.ID_Type_Partner)
                
                if self.partner_id:
                    partner = session.get(Partner, self.partner_id)
                    if partner:
                        self.name_input.setText(partner.Company_Name or "")
                        self.director_input.setText(partner.Director_Name or "")
                        self.phone_input.setText(partner.Phone or "")
                        self.rating_input.setText(str(partner.Rating or 0))
                        self.email_input.setText(partner.Email or "")
                        self.address_input.setText(partner.Legal_Address or "")
                        
                        if partner.ID_Type_partner:
                            for i in range(self.type_combo.count()):
                                if self.type_combo.itemData(i) == partner.ID_Type_partner:
                                    self.type_combo.setCurrentIndex(i)
                                    break
            finally:
                session.close()
            
        except Exception as e:
            logger.error(f"Ошибка загрузки данных: {e}")
            error_dialog = QMessageBox(self)
            error_dialog.setWindowTitle("Ошибка")
            error_dialog.setText(f"Не удалось загрузить данные: {str(e)}")
            error_dialog.setIcon(QMessageBox.Icon.Critical)
            error_dialog.setStyleSheet(STYLES["messagebox_style"])
            
            ok_button = error_dialog.addButton("OK", QMessageBox.ButtonRole.AcceptRole)
            ok_button.setStyleSheet(STYLES["button_primary"])
            error_dialog.exec()
    
    def validate_input(self):
        """Валидация введенных данных"""
        errors = []
        
        if not self.name_input.text().strip():
            errors.append("Введите наименование партнера")
        
        if self.type_combo.currentIndex() == 0:
            errors.append("Выберите тип партнера")
        
        try:
            rating = int(self.rating_input.text() or 0)
            if rating < 0 or rating > 100:
                errors.append("Рейтинг должен быть от 0 до 100")
        except ValueError:
            errors.append("Рейтинг должен быть целым числом")
        
        return errors
    
    def save_partner(self):
        """Сохранение партнера"""
        errors = self.validate_input()
        if errors:
            warning_dialog = QMessageBox(self)
            warning_dialog.setWindowTitle("Ошибка")
            warning_dialog.setText("\n".join(errors))
            warning_dialog.setIcon(QMessageBox.Icon.Warning)
            warning_dialog.setStyleSheet(STYLES["messagebox_style"])
            
            ok_button = warning_dialog.addButton("OK", QMessageBox.ButtonRole.AcceptRole)
            ok_button.setStyleSheet(STYLES["button_primary"])
            warning_dialog.exec()
            return
        
        try:
            session = db.get_session()
            
            try:
                if self.partner_id:
                    partner = session.get(Partner, self.partner_id)
                    if not partner:
                        error_dialog = QMessageBox(self)
                        error_dialog.setWindowTitle("Ошибка")
                        error_dialog.setText("Партнер не найден")
                        error_dialog.setIcon(QMessageBox.Icon.Critical)
                        error_dialog.setStyleSheet(STYLES["messagebox_style"])
                        
                        ok_button = error_dialog.addButton("OK", QMessageBox.ButtonRole.AcceptRole)
                        ok_button.setStyleSheet(STYLES["button_primary"])
                        error_dialog.exec()
                        return
                else:
                    partner = Partner()
                
                partner.Company_Name = self.name_input.text().strip()
                partner.ID_Type_partner = self.type_combo.currentData()
                partner.Director_Name = self.director_input.text().strip()
                partner.Phone = self.phone_input.text().strip()
                partner.Rating = int(self.rating_input.text() or 0)
                partner.Email = self.email_input.text().strip()
                partner.Legal_Address = self.address_input.text().strip()
                partner.Created_date = datetime.utcnow()
                
                if not self.partner_id:
                    session.add(partner)
                
                session.commit()
                
                success_dialog = QMessageBox(self)
                success_dialog.setWindowTitle("Успешно")
                success_dialog.setText("Данные сохранены")
                success_dialog.setIcon(QMessageBox.Icon.Information)
                success_dialog.setStyleSheet(STYLES["messagebox_style"])
                
                ok_button = success_dialog.addButton("OK", QMessageBox.ButtonRole.AcceptRole)
                ok_button.setStyleSheet(STYLES["button_primary"])
                success_dialog.exec()
                
                self.accept()
                
            finally:
                session.close()
            
        except Exception as e:
            logger.error(f"Ошибка сохранения: {e}")
            error_dialog = QMessageBox(self)
            error_dialog.setWindowTitle("Ошибка")
            error_dialog.setText(f"Не удалось сохранить: {str(e)}")
            error_dialog.setIcon(QMessageBox.Icon.Critical)
            error_dialog.setStyleSheet(STYLES["messagebox_style"])
            
            ok_button = error_dialog.addButton("OK", QMessageBox.ButtonRole.AcceptRole)
            ok_button.setStyleSheet(STYLES["button_primary"])
            error_dialog.exec()

class SalesHistoryWidget(QWidget):
    """Окно истории продаж"""
    def __init__(self, partner_id, parent=None):
        super().__init__(parent)
        self.partner_id = partner_id
        self.main_window = parent
        self.setup_ui()
        self.load_sales_history()
        
    def setup_ui(self):
        """Настройка интерфейса"""
        self.setStyleSheet("background-color: white;")
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(15, 15, 15, 15)
        
        header_layout = QHBoxLayout()
        
        back_btn = QPushButton("← Назад")
        back_btn.setStyleSheet(STYLES["button_secondary"])
        back_btn.clicked.connect(self.go_back)
        header_layout.addWidget(back_btn)
        
        header_layout.addStretch()
        
        title_label = QLabel("История продаж")
        title_label.setStyleSheet("""
            font-family: 'Segoe UI';
            font-size: 22px;
            font-weight: bold;
            color: #333333;
            padding: 10px 0;
            qproperty-alignment: AlignCenter;
        """)
        header_layout.addWidget(title_label)
        
        header_layout.addStretch()
        layout.addLayout(header_layout)
        
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setStyleSheet(STYLES["scroll_area"])
        
        self.content_widget = QWidget()
        self.content_layout = QVBoxLayout(self.content_widget)
        self.content_layout.setSpacing(0)
        self.content_layout.setContentsMargins(0, 0, 0, 0)
        
        scroll_area.setWidget(self.content_widget)
        layout.addWidget(scroll_area, 1)
    
    def load_sales_history(self):
        """Загрузка истории продаж"""
        try:
            session = db.get_session()
            
            try:
                sales = db.get_partner_sales_history(self.partner_id)
                
                if not sales:
                    no_data_label = QLabel("Нет данных о продажах")
                    no_data_label.setStyleSheet("""
                        font-family: 'Segoe UI';
                        font-size: 14px;
                        color: #666666;
                        text-align: center;
                        padding: 40px;
                        background-color: #F4E8D3;
                        border: none;
                    """)
                    no_data_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
                    self.content_layout.addWidget(no_data_label)
                    return
                
                for sale in sales:
                    sale_frame = QFrame()
                    # Бежевый фон для карточек истории без границ
                    sale_frame.setStyleSheet("""
                        QFrame {
                            background-color: #F4E8D3;
                            border: none;
                            padding: 15px;
                            margin: 0;
                        }
                    """)
                    
                    sale_layout = QVBoxLayout(sale_frame)
                    sale_layout.setSpacing(8)
                    
                    date_label = QLabel(sale.Sale_Date.strftime("%d.%m.%Y"))
                    date_label.setStyleSheet(STYLES["type_label"])
                    sale_layout.addWidget(date_label)
                    
                    if sale.product:
                        product_info = f"{sale.product.Name} - {sale.Quantity} шт."
                        product_label = QLabel(product_info)
                        product_label.setStyleSheet("""
                            font-family: 'Segoe UI';
                            font-size: 14px;
                            font-weight: 600;
                            color: #333333;
                            margin: 8px 0 4px 0;
                        """)
                        sale_layout.addWidget(product_label)
                    
                    self.content_layout.addWidget(sale_frame)
                
                self.content_layout.addStretch()
                
            finally:
                session.close()
                
        except Exception as e:
            logger.error(f"Ошибка загрузки истории продаж: {e}")
            error_label = QLabel(f"Ошибка загрузки данных: {str(e)}")
            error_label.setStyleSheet("""
                font-family: 'Segoe UI';
                font-size: 14px;
                color: #E74C3C;
                text-align: center;
                padding: 40px;
                background-color: #F4E8D3;
                border: none;
            """)
            error_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            self.content_layout.addWidget(error_label)
    
    def go_back(self):
        """Возврат к списку партнеров"""
        if self.main_window:
            self.main_window.show_partners_list()

class MaterialCalculatorDialog(QDialog):
    """Диалог расчета материалов"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
        self.load_data()
        
    def setup_ui(self):
        """Настройка интерфейса"""
        self.setWindowTitle("Калькулятор материалов")
        self.setMinimumWidth(400)
        self.setStyleSheet(STYLES["dialog_style"])
        
        main_layout = QVBoxLayout(self)
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(20, 20, 20, 20)
        
        title_label = QLabel("Расчет материалов")
        title_label.setStyleSheet("""
            font-family: 'Segoe UI';
            font-size: 22px;
            font-weight: bold;
            color: #333333;
            margin-bottom: 15px;
            qproperty-alignment: AlignCenter;
        """)
        main_layout.addWidget(title_label)
        
        form_widget = QWidget()
        form_layout = QFormLayout(form_widget)
        form_layout.setSpacing(10)
        form_layout.setContentsMargins(5, 5, 5, 5)
        form_layout.setLabelAlignment(Qt.AlignmentFlag.AlignLeft)
        
        label_style = STYLES["form_label"]
        
        self.product_type_combo = QComboBox()
        self.product_type_combo.setStyleSheet(STYLES["input_style"])
        
        product_type_label = QLabel("Тип продукции:")
        product_type_label.setStyleSheet(label_style)
        form_layout.addRow(product_type_label, self.product_type_combo)
        
        self.material_type_combo = QComboBox()
        self.material_type_combo.setStyleSheet(STYLES["input_style"])
        
        material_type_label = QLabel("Тип материала:")
        material_type_label.setStyleSheet(label_style)
        form_layout.addRow(material_type_label, self.material_type_combo)
        
        self.product_quantity_input = QSpinBox()
        self.product_quantity_input.setStyleSheet(STYLES["input_style"])
        self.product_quantity_input.setRange(1, 1000000)
        self.product_quantity_input.setValue(1)
        
        quantity_label = QLabel("Количество продукции:")
        quantity_label.setStyleSheet(label_style)
        form_layout.addRow(quantity_label, self.product_quantity_input)
        
        self.param1_input = QDoubleSpinBox()
        self.param1_input.setStyleSheet(STYLES["input_style"])
        self.param1_input.setRange(0.1, 1000000)
        self.param1_input.setValue(1.0)
        self.param1_input.setDecimals(2)
        
        param1_label = QLabel("Параметр 1 (м²):")
        param1_label.setStyleSheet(label_style)
        form_layout.addRow(param1_label, self.param1_input)
        
        self.param2_input = QDoubleSpinBox()
        self.param2_input.setStyleSheet(STYLES["input_style"])
        self.param2_input.setRange(0.1, 1000000)
        self.param2_input.setValue(1.0)
        self.param2_input.setDecimals(2)
        
        param2_label = QLabel("Параметр 2 (толщина, см):")
        param2_label.setStyleSheet(label_style)
        form_layout.addRow(param2_label, self.param2_input)
        
        main_layout.addWidget(form_widget)
        
        self.result_label = QLabel("")
        # Бежевый фон для результата без границ
        self.result_label.setStyleSheet("""
            font-family: 'Segoe UI';
            font-size: 16px;
            font-weight: bold;
            color: #333333;
            padding: 15px;
            background-color: #F4E8D3;
            border: none;
            min-height: 50px;
        """)
        self.result_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.result_label.setWordWrap(True)
        main_layout.addWidget(self.result_label)
        
        main_layout.addStretch()
        
        buttons_layout = QHBoxLayout()
        buttons_layout.setSpacing(10)
        
        self.calculate_btn = QPushButton("Рассчитать")
        self.calculate_btn.setStyleSheet(STYLES["button_primary"])
        self.calculate_btn.clicked.connect(self.calculate_materials)
        self.calculate_btn.setFixedSize(100, 35)
        
        self.close_btn = QPushButton("Закрыть")
        self.close_btn.setStyleSheet(STYLES["button_secondary"])
        self.close_btn.clicked.connect(self.close)
        self.close_btn.setFixedSize(100, 35)
        
        buttons_layout.addStretch()
        buttons_layout.addWidget(self.calculate_btn)
        buttons_layout.addWidget(self.close_btn)
        
        main_layout.addLayout(buttons_layout)
    
    def load_data(self):
        """Загрузка данных для комбобоксов"""
        try:
            session = db.get_session()
            
            try:
                # Загружаем типы продукции
                product_types = session.query(TypeProduct).all()
                self.product_type_combo.clear()
                self.product_type_combo.addItem("-- Выберите тип --", None)
                
                if not product_types:
                    # Добавляем примерные данные, если таблица пуста
                    sample_product_types = [
                        {"id": 1, "name": "Напольное покрытие"},
                        {"id": 2, "name": "Стеновые панели"},
                        {"id": 3, "name": "Потолочные системы"}
                    ]
                    for pt in sample_product_types:
                        self.product_type_combo.addItem(pt["name"], pt["id"])
                else:
                    for pt in product_types:
                        self.product_type_combo.addItem(pt.Name, pt.ID_Type_Product)
                
                # Загружаем типы материалов
                material_types = session.query(TypeMaterial).all()
                self.material_type_combo.clear()
                self.material_type_combo.addItem("-- Выберите тип --", None)
                
                if not material_types:
                    # Добавляем примерные данные, если таблица пуста
                    sample_material_types = [
                        {"id": 1, "name": "Ламинат"},
                        {"id": 2, "name": "Паркет"},
                        {"id": 3, "name": "Линолеум"},
                        {"id": 4, "name": "Керамическая плитка"},
                        {"id": 5, "name": "Ковролин"}
                    ]
                    for mt in sample_material_types:
                        self.material_type_combo.addItem(mt["name"], mt["id"])
                else:
                    for mt in material_types:
                        self.material_type_combo.addItem(mt.Name, mt.ID_Type_Material)
                    
            finally:
                session.close()
                
        except Exception as e:
            logger.error(f"Ошибка загрузки данных: {e}")
            QMessageBox.warning(self, "Ошибка", "Не удалось загрузить данные для расчета")
    
    def calculate_materials(self):
        """Расчет необходимого количества материалов"""
        try:
            product_type_id = self.product_type_combo.currentData()
            material_type_id = self.material_type_combo.currentData()
            product_quantity = self.product_quantity_input.value()
            param1 = self.param1_input.value()
            param2 = self.param2_input.value()
            
            if not product_type_id or not material_type_id:
                QMessageBox.warning(self, "Ошибка", "Выберите тип продукции и тип материала")
                return
            
            if product_quantity <= 0 or param1 <= 0 or param2 <= 0:
                QMessageBox.warning(self, "Ошибка", "Все значения должны быть положительными")
                return
            
            # Используем функцию из database.py
            result = db.calculate_material_required(
                product_type_id, material_type_id, product_quantity, param1, param2
            )
            
            if result == -1:
                # Если функция вернула ошибку, используем простую формулу
                # Площадь * толщина * количество * коэффициент (0.001 для перевода в м³)
                simple_result = param1 * param2 * product_quantity * 0.001
                result_text = f"Требуется материала: {simple_result:.2f} м³"
                color = "#27AE60"
            else:
                result_text = f"Требуется материала: {result} единиц"
                color = "#27AE60"
            
            self.result_label.setText(result_text)
            self.result_label.setStyleSheet(f"""
                font-family: 'Segoe UI';
                font-size: 16px;
                font-weight: bold;
                color: {color};
                padding: 15px;
                background-color: #F4E8D3;
                border: none;
                min-height: 50px;
            """)
                
        except Exception as e:
            logger.error(f"Ошибка расчета: {e}")
            QMessageBox.critical(self, "Ошибка", f"Не удалось выполнить расчет: {str(e)}")

class MainWindow(QMainWindow):
    """Главное окно приложения"""
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Мастер пол - Управление партнерами")
        self.setGeometry(100, 100, 900, 650)
        
        # Инициализация БД
        self.init_database()
        
        # Устанавливаем иконку
        self.setup_icon()
        
        self.setup_ui()
        
    def init_database(self):
        """Инициализация базы данных"""
        try:
            db.create_tables()
            logger.info("База данных инициализирована")
        except Exception as e:
            logger.error(f"Ошибка инициализации БД: {e}")
            error_dialog = QMessageBox(self)
            error_dialog.setWindowTitle("Ошибка БД")
            error_dialog.setText(f"Не удалось инициализировать базу данных: {str(e)}\nПроверьте подключение к PostgreSQL.")
            error_dialog.setIcon(QMessageBox.Icon.Critical)
            error_dialog.setStyleSheet(STYLES["messagebox_style"])
            
            ok_button = error_dialog.addButton("OK", QMessageBox.ButtonRole.AcceptRole)
            ok_button.setStyleSheet(STYLES["button_primary"])
            error_dialog.exec()
    
    def setup_icon(self):
        """Загрузка иконки приложения из ресурсов"""
        try:
            icon_paths = ["resources/icon.ico", "icon.ico", "../icon.ico"]
            for path in icon_paths:
                if os.path.exists(path):
                    self.setWindowIcon(QIcon(path))
                    return
        except Exception as e:
            logger.error(f"Ошибка загрузки иконки: {e}")
    
    def setup_ui(self):
        """Настройка интерфейса"""
        self.setStyleSheet(STYLES["main_window"])
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        layout = QVBoxLayout(central_widget)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        self.stack = QStackedWidget()
        
        self.partners_widget = PartnersListWidget(self)
        self.stack.addWidget(self.partners_widget)
        
        layout.addWidget(self.stack)
    
    def show_sales_history(self, partner_id):
        """Показать историю продаж"""
        history_widget = SalesHistoryWidget(partner_id, self)
        self.stack.addWidget(history_widget)
        self.stack.setCurrentWidget(history_widget)
    
    def show_partners_list(self):
        """Показать список партнеров"""
        while self.stack.count() > 1:
            widget = self.stack.widget(1)
            self.stack.removeWidget(widget)
            widget.deleteLater()
        
        self.stack.setCurrentWidget(self.partners_widget)
        self.partners_widget.load_partners()
    
    def show_calculator(self):
        """Показать калькулятор материалов"""
        dialog = MaterialCalculatorDialog(self)
        dialog.exec()

def main():
    """Точка входа"""
    app = QApplication(sys.argv)
    
    font = QFont("Segoe UI", 9)
    app.setFont(font)
    
    setup_messagebox()
    
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()