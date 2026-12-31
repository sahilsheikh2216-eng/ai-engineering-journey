from sqlalchemy.orm import Session
import model , schema

def get_employees(db: Session):
    return db.query(model.Employee).all()

def get_employee(db:Session,emp_id:int):
    return (
        db
        .query(model.Employee)
        .filter(model.Employee.id == emp_id)
        .first()
    )
    
def create_employee(db:Session , employee: schema.EmployeeCreate):
    db_employee = model.Employee(
        name = employee.name, email= employee.email
        
    ) 
    db.add(db_employee)
    db.commit()
    db.refresh()
    return db_employee

def update_employee(db:Session, id:int, employee:schema.Employeeupdate):
    db_employee = db.query(model.Employee).filter(model.Employee.id == emp_id).first()
    if db_employee:
        db_employee.name == employee.name
        db_employee.email == employee.email
        db.refresh(db_employee)
        return db_employee
    

def delete_employee(db:Session, emp_id:int):
    db_employee = db.query(model.Employee).filter(model.Employee.id == emp_id).first()
    if db_employee:
        db.delete(db_employee)
        db.commit()