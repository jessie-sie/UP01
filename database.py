from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, scoped_session
from models import Base
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class Database:
    def __init__(self, connection_string="postgresql+psycopg2://postgres:1@localhost:5433/postgres"):
        """
        Инициализация подключения к базе данных
        
        Args:
            connection_string: строка подключения к БД
        """
        try:
            self.engine = create_engine(connection_string)
            self.Session = scoped_session(sessionmaker(bind=self.engine))
            
            # Проверяем подключение
            with self.engine.connect() as conn:
                conn.execute(text("SELECT 1"))
                print("Успешное подключение к базе данных!")
            
            logger.info("Подключение к базе данных установлено успешно")
            
        except Exception as e:
            logger.error(f"Ошибка подключения к базе данных: {e}")
            print(f"Ошибка подключения: {e}")
            raise
    
    def create_tables(self):
        """Создание таблиц в базе данных"""
        try:
            # Создаем схему master_pol если она не существует
            with self.engine.connect() as conn:
                conn.execute(text("CREATE SCHEMA IF NOT EXISTS master_pol"))
                conn.commit()
            
            Base.metadata.create_all(self.engine)
            logger.info("Таблицы созданы успешно")
            print("Таблицы созданы успешно")
        except Exception as e:
            logger.error(f"Ошибка создания таблиц: {e}")
            raise
    
    def get_session(self):
        """Получение сессии для работы с БД"""
        return self.Session()
    
    def close_session(self):
        """Закрытие сессии"""
        self.Session.remove()
    
    def calculate_partner_discount(self, partner_id):
        """
        Расчет скидки для партнера на основе общего количества реализованной продукции
        
        Args:
            partner_id: ID партнера
            
        Returns:
            float: процент скидки (0-15%)
        """
        try:
            session = self.get_session()
            
            # Суммируем количество проданной продукции
            from models import Sales
            from sqlalchemy import func
            
            total_quantity = session.query(func.sum(Sales.Quantity))\
                .filter(Sales.ID_Partner == partner_id)\
                .scalar()
            
            total_quantity = total_quantity or 0
            
            # Расчет скидки по условиям
            if total_quantity < 10000:
                discount = 0
            elif total_quantity < 50000:
                discount = 5
            elif total_quantity < 300000:
                discount = 10
            else:
                discount = 15
            
            session.close()
            return discount
            
        except Exception as e:
            logger.error(f"Ошибка расчета скидки: {e}")
            return 0
    
    def get_partner_sales_history(self, partner_id):
        """
        Получение истории продаж партнера
        
        Args:
            partner_id: ID партнера
            
        Returns:
            list: список продаж с информацией о продукте
        """
        try:
            session = self.get_session()
            
            from models import Sales, Product
            from sqlalchemy.orm import joinedload
            
            sales = session.query(Sales)\
                .join(Product, Sales.ID_Product == Product.ID_Product)\
                .filter(Sales.ID_Partner == partner_id)\
                .order_by(Sales.Sale_Date.desc())\
                .all()
            
            session.close()
            return sales
            
        except Exception as e:
            logger.error(f"Ошибка получения истории продаж: {e}")
            return []
    
    def calculate_material_required(self, product_type_id, material_type_id, 
                                   product_quantity, param1, param2):
        """
        Расчет количества материала, требуемого для производства продукции
        
        Args:
            product_type_id: ID типа продукции
            material_type_id: ID типа материала
            product_quantity: количество получаемой продукции
            param1: первый параметр продукции
            param2: второй параметр продукции
            
        Returns:
            int: количество необходимого материала или -1 при ошибке
        """
        try:
            if product_quantity <= 0 or param1 <= 0 or param2 <= 0:
                return -1
            
            session = self.get_session()
            
            # Получаем коэффициент типа продукции
            from models import ProductTypeCoefficient, TypeMaterial
            product_coeff = session.query(ProductTypeCoefficient)\
                .filter(ProductTypeCoefficient.ID_Type_Product == product_type_id)\
                .first()
            
            # Получаем процент брака материала
            material_defect = session.query(TypeMaterial.Defect_Percent)\
                .filter(TypeMaterial.ID_Type_Material == material_type_id)\
                .scalar()
            
            if not product_coeff or material_defect is None:
                session.close()
                return -1
            
            # Расчет: произведение параметров * коэффициент * количество
            material_per_unit = param1 * param2 * product_coeff.Coefficient
            
            # Учет брака материала
            total_material = material_per_unit * product_quantity
            total_with_defect = total_material / (1 - material_defect / 100)
            
            # Округляем в большую сторону до целого числа
            result = int(total_with_defect) + (1 if total_with_defect % 1 > 0 else 0)
            
            session.close()
            return result
            
        except Exception as e:
            logger.error(f"Ошибка расчета материала: {e}")
            return -1

# Создаем глобальный экземпляр базы данных
db = Database()