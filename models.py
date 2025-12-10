from sqlalchemy import (
    Column,
    Integer,
    String,
    Date,
    Float,
    ForeignKey,
    Text,
    Boolean,
    DateTime,
    Numeric
)
from sqlalchemy.orm import declarative_base, relationship
from datetime import datetime

Base = declarative_base()

class TypePartner(Base):
    __tablename__ = 'Type_Partner'
    __table_args__ = {'schema': 'master_pol'}
    
    ID_Type_Partner = Column(Integer, primary_key=True, autoincrement=True)
    Name = Column(String(100), nullable=False)
    
    partners = relationship("Partner", back_populates="type_partner")

class Partner(Base):
    __tablename__ = 'Partner'
    __table_args__ = {'schema': 'master_pol'}
    
    ID_Partner = Column(Integer, primary_key=True, autoincrement=True)
    ID_Type_partner = Column(Integer, ForeignKey('master_pol.Type_Partner.ID_Type_Partner'), nullable=False)
    Company_Name = Column(String(200), nullable=False)
    Legal_Address = Column(Text)
    INN = Column(String(20))
    Director_Name = Column(String(150))
    Phone = Column(String(20))
    Email = Column(String(100))
    Logo = Column(Text)  # URL или путь к изображению
    Rating = Column(Integer, default=0)
    Created_date = Column(DateTime, default=datetime.utcnow)
    
    type_partner = relationship("TypePartner", back_populates="partners")
    rating_history = relationship("RatingHistory", back_populates="partner")
    sales = relationship("Sales", back_populates="partner")
    orders = relationship("Order", back_populates="partner")

class RatingHistory(Base):
    __tablename__ = 'Rating_History'
    __table_args__ = {'schema': 'master_pol'}
    
    ID_Rating_History = Column(Integer, primary_key=True, autoincrement=True)
    ID_Partner = Column(Integer, ForeignKey('master_pol.Partner.ID_Partner'), nullable=False)
    Old_Rating = Column(Integer)
    New_Rating = Column(Integer, nullable=False)
    Changed_By = Column(String(100))
    Change_Reason = Column(Text)
    Change_Date = Column(DateTime, default=datetime.utcnow)
    
    partner = relationship("Partner", back_populates="rating_history")

class Sales(Base):
    __tablename__ = 'Sales'
    __table_args__ = {'schema': 'master_pol'}
    
    ID_Sales = Column(Integer, primary_key=True, autoincrement=True)
    ID_Partner = Column(Integer, ForeignKey('master_pol.Partner.ID_Partner'), nullable=False)
    ID_Product = Column(Integer, ForeignKey('master_pol.Product.ID_Product'), nullable=False)
    Quantity = Column(Integer, nullable=False)
    Sale_Date = Column(Date, nullable=False)
    Created_date = Column(DateTime, default=datetime.utcnow)
    
    partner = relationship("Partner", back_populates="sales")
    product = relationship("Product", back_populates="sales")

class Employees(Base):
    __tablename__ = 'Employees'
    __table_args__ = {'schema': 'master_pol'}
    
    ID_Employees = Column(Integer, primary_key=True, autoincrement=True)
    Full_Name = Column(String(150), nullable=False)
    Birth_Date = Column(Date)
    Passport_Data = Column(Text)
    Bank_Details = Column(Text)
    Family_Status = Column(String(50))
    Health_Status = Column(Text)
    Position = Column(String(100))
    Access_Card = Column(String(50))
    
    orders = relationship("Order", back_populates="employee")

class StatusOrder(Base):
    __tablename__ = 'Status_order'
    __table_args__ = {'schema': 'master_pol'}
    
    ID_Status_order = Column(Integer, primary_key=True, autoincrement=True)
    Name = Column(String(50), nullable=False, unique=True)
    
    orders = relationship("Order", back_populates="status")

class Order(Base):
    __tablename__ = 'State_order'  # Используем имя из ER-диаграммы
    __table_args__ = {'schema': 'master_pol'}
    
    ID_Order = Column(Integer, primary_key=True, autoincrement=True)
    ID_Partner = Column(Integer, ForeignKey('master_pol.Partner.ID_Partner'), nullable=False)
    ID_Employees = Column(Integer, ForeignKey('master_pol.Employees.ID_Employees'))
    ID_Status_order = Column(Integer, ForeignKey('master_pol.Status_order.ID_Status_order'), nullable=False)
    Creation_Date = Column(DateTime, default=datetime.utcnow)
    Prepayment_Date = Column(Date)
    Completion_Date = Column(Date)
    Total_Sum = Column(Numeric(10, 2), default=0)
    Discount_applied = Column(Numeric(5, 2), default=0)
    
    partner = relationship("Partner", back_populates="orders")
    employee = relationship("Employees", back_populates="orders")
    status = relationship("StatusOrder", back_populates="orders")
    items = relationship("OrderItems", back_populates="order")

class OrderItems(Base):
    __tablename__ = 'Order_Items'
    __table_args__ = {'schema': 'master_pol'}
    
    ID_Order_Items = Column(Integer, primary_key=True, autoincrement=True)
    ID_Order = Column(Integer, ForeignKey('master_pol.State_order.ID_Order'), nullable=False)
    ID_Product = Column(Integer, ForeignKey('master_pol.Product.ID_Product'), nullable=False)
    Quantity = Column(Integer, nullable=False, default=1)
    Unit_Price = Column(Numeric(10, 2), nullable=False)
    Production_Date = Column(Date)
    Created_date = Column(DateTime, default=datetime.utcnow)
    
    order = relationship("Order", back_populates="items")
    product = relationship("Product", back_populates="order_items")

class TypeProduct(Base):
    __tablename__ = 'Type_Product'
    __table_args__ = {'schema': 'master_pol'}
    
    ID_Type_Product = Column(Integer, primary_key=True, autoincrement=True)
    Name = Column(String(100), nullable=False, unique=True)
    
    products = relationship("Product", back_populates="type_product")

class Product(Base):
    __tablename__ = 'Product'
    __table_args__ = {'schema': 'master_pol'}
    
    ID_Product = Column(Integer, primary_key=True, autoincrement=True)
    Article = Column(String(50), unique=True, nullable=False)
    ID_Type_Product = Column(Integer, ForeignKey('master_pol.Type_Product.ID_Type_Product'), nullable=False)
    Name = Column(String(200), nullable=False)
    Description = Column(Text)
    Image = Column(Text)  # URL или путь к изображению
    Min_Price = Column(Numeric(10, 2), nullable=False)
    Package = Column(String(100))
    Net_Weight = Column(Float)
    Gross_Weight = Column(Float)
    Quality_certificate = Column(String(100))
    Standart_Number = Column(String(50))
    Production_Time = Column(Integer)  # в днях
    Cost_Price = Column(Numeric(10, 2))
    Workshop_Number = Column(String(20))
    
    type_product = relationship("TypeProduct", back_populates="products")
    sales = relationship("Sales", back_populates="product")
    order_items = relationship("OrderItems", back_populates="product")

# Добавим недостающие модели для калькулятора материалов

class ProductTypeCoefficient(Base):
    __tablename__ = 'Product_Type_Coefficient'
    __table_args__ = {'schema': 'master_pol'}
    
    ID_Product_Type_Coefficient = Column(Integer, primary_key=True, autoincrement=True)
    ID_Type_Product = Column(Integer, ForeignKey('master_pol.Type_Product.ID_Type_Product'), nullable=False)
    Coefficient = Column(Float, nullable=False, default=1.0)
    Description = Column(Text)
    
    type_product = relationship("TypeProduct")

class TypeMaterial(Base):
    __tablename__ = 'Type_Material'
    __table_args__ = {'schema': 'master_pol'}
    
    ID_Type_Material = Column(Integer, primary_key=True, autoincrement=True)
    Name = Column(String(100), nullable=False, unique=True)
    Defect_Percent = Column(Float, default=0.0)  # Процент брака материала
    Unit = Column(String(20), default="шт")  # Единица измерения
    Description = Column(Text)

# Добавим модель для связи материалов с продукцией
class MaterialUsage(Base):
    __tablename__ = 'Material_Usage'
    __table_args__ = {'schema': 'master_pol'}
    
    ID_Material_Usage = Column(Integer, primary_key=True, autoincrement=True)
    ID_Product = Column(Integer, ForeignKey('master_pol.Product.ID_Product'), nullable=False)
    ID_Type_Material = Column(Integer, ForeignKey('master_pol.Type_Material.ID_Type_Material'), nullable=False)
    Quantity_Per_Unit = Column(Float, nullable=False)  # Количество материала на единицу продукции
    Notes = Column(Text)
    
    product = relationship("Product")
    material = relationship("TypeMaterial")