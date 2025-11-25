from . import db
from flask_login import UserMixin
from datetime import datetime

class User(db.Model, UserMixin):
    name=db.Column(db.String(150),unique=True, nullable=False)
    email=db.Column(db.String(150),unique=True,nullable=False)
    password_hash=db.Column(db.String(200),nullable=False)
    role=db.Column(db.String(150),nullable=False,default='student')

class Store_list(db.Model):
    __tablename__ = 'store'
    store_id=db.Column(db.Integer,primary_key=True)
    store_name=db.Column(db.String(150),unique=True, nullable=False)
    email=db.Column(db.String(150),unique=True,nullable=False)
    address=db.Column(db.String(250),nullable=False)
    contact=db.Column(db.String(15),nullable=False)
    created_on=db.column(db.Datetime,nullable=False,default=datetime.utcnow)

class Employee_List(db.Model):
    __tablename__ = 'employee_profiles'
    store_id=db.Column(db.Integer,db.ForeignKey('store.id'),nullable=False)
    store_name=db.Column(db.String(150),unique=True, nullable=False)
    employee_name=db.Column(db.String(150),unique=True, nullable=False)
    employee_email=db.Column(db.String(150),unique=True,nullable=False)
    role=db.Column(db.String(150),nullable=False)
    contact=db.column(db.string(15),nullable=False)
    created_on=db.column(db.Datetime,nullable=False,default=datetime.utcnow)
    hourly_rate=db.Column(db.Float,nullable=False)

class Attendance_logs(db.Model):
    _tablename_='attendance_logs'
    Employee_id=db.Column(db.Integer,db.ForeignKey('employee_profiles.employee.id'),nullable=False)
    employee_name=db.Column(db.String(150),db.ForeignKey('employee_profiles.employee.name'), nullable=False)
    store_name=db.Column(db.String(150),db.ForeignKey('employee_profiles.store_name'), nullable=False)
    check_in=db.Column(db.DateTime,nullable=False,default=datetime.utcnow)
    check_out=db.Column(db.DateTime,nullable=False)
    worked_hours=db.Column(db.decimal,nullable=False)
    notes=db.Column(db.String(150),nullable=False)

class Employee_reports(db.Model):
    _tablename_='employee_reports'
    id=db.Column(db.Integer,primary_key=True)
    employee_name=db.Column(db.String(150),db.ForeignKey('employee_profiles.employee.name'), nullable=False)
    store_name=db.Column(db.String(150),db.ForeignKey('employee_profiles.store_name'), nullable=False)
    from_date=db.Column(db.Datetime,nullable=False)
    to_date=db.Column(db.Datetime,nullble=False)
    worked_hours=db.Column(db.decimal,nullable=False)
    calculated_amount=db.Column(db.decimal,nullable=False)
    generated_on=db.Column(db.datetime,nullable=False,default=datetime.utcnow)



