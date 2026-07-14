"""
PHẦN 1: PHÂN TÍCH THIẾT KẾ MÔ HÌNH THỰC THỂ (SUPPLY CHAIN)

1. Thiết kế Quan hệ 1-1 (Package <-> Waybill):
- Khóa ngoại 'package_id' được đặt ở bảng phụ 'waybills'.
- Để đảm bảo tính độc bản (mỗi kiện hàng chỉ có duy nhất một vận đơn), cột 'package_id' có ràng buộc 'unique=True'.
- Phía class 'Package', relationship 'waybill' được cấu hình 'uselist=False' để trả về một thực thể đơn thay vì danh sách.

2. Thiết kế Quan hệ 1-N (Warehouse <-> Package):
- Khóa ngoại 'warehouse_id' được định nghĩa ở bảng phía 'Nhiều' là 'packages'.
- Class 'Warehouse' định nghĩa relationship 'packages' để truy xuất toàn bộ kiện hàng trong kho.
- Class 'Package' khai báo relationship 'warehouse' kết nối ngược lại nhà kho chứa nó.

3. Thiết kế Quan hệ N-N (Package <-> Truck):
- Bảng trung gian 'package_truck' được khai báo dưới dạng đối tượng Table của SQLAlchemy.
- Hai trường khóa ngoại 'package_id' và 'truck_id' cùng làm khóa chính phức hợp (composite primary key).
- Cả hai class 'Package' và 'Truck' sử dụng cấu hình 'secondary=package_truck' để thiết lập cầu nối liên kết ORM.
"""

from sqlalchemy import Column, Integer, String, Float, ForeignKey, Table
from sqlalchemy.orm import relationship
from database import Base

package_truck = Table(
    "package_truck",
    Base.metadata,
    Column("package_id", Integer, ForeignKey("packages.id"), primary_key=True),
    Column("truck_id", Integer, ForeignKey("trucks.id"), primary_key=True)
)

class Warehouse(Base):
    __tablename__ = "warehouses"

    id = Column(Integer, primary_key=True, index=True)
    warehouse_name = Column(String(100), nullable=False)
    location = Column(String(255), nullable=False)

    packages = relationship("Package", back_populates="warehouse")

class Package(Base):
    __tablename__ = "packages"

    id = Column(Integer, primary_key=True, index=True)
    package_code = Column(String(50), unique=True, nullable=False)
    weight = Column(Float, nullable=False)

    warehouse_id = Column(Integer, ForeignKey("warehouses.id"))
    warehouse = relationship("Warehouse", back_populates="packages")

    waybill = relationship("Waybill", back_populates="package", uselist=False)

    trucks = relationship("Truck", secondary=package_truck, back_populates="packages")

class Waybill(Base):
    __tablename__ = "waybills"

    id = Column(Integer, primary_key=True, index=True)
    tracking_number = Column(String(100), nullable=False)
    shipping_status = Column(String(50), nullable=False)

    package_id = Column(Integer, ForeignKey("packages.id"), unique=True)
    package = relationship("Package", back_populates="waybill")

class Truck(Base):
    __tablename__ = "trucks"

    id = Column(Integer, primary_key=True, index=True)
    license_plate = Column(String(20), nullable=False)

    packages = relationship("Package", secondary=package_truck, back_populates="trucks")