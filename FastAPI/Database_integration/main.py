from sqlalachemy.orm import Session 
from database import engine , SessionLocal , Base
from typing import List
import curd , model,schema
from fastapi import FastAPI, HTTPexception, Depeds

Base.medtadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()    
     
     
# create an employee
@app.post('/employees', response_model = schema.EmployeeOut)
def create_employee(employee: schema.EmployeeCreate, db:Session = Depeds(get_db)):
    return curd.create_employee(db,employee)    


#get all employee

@app.get('/employees', response_model= List[schema.EmployeeOut ] )
def get_employees(db:Session = Depeds(get_db)):
    return curd.get_employees(db)


#get a specific employee

@app.get('/employees/{emp_id}', response_model = schema.EmployeeOut)
def get_employee(emp_id:int, db:Session = Depeds(get_db) ):

    employee = curd.get_employee(db , emp_id)
    
    if employee is None:
        raise HTTPexception(status_code = 404 , detail = 'employee is not there ')
    return employee
    
    
#update a employee
@app.put('/employees/{emp_id}', response_model=schema.EmployeeOut)
def update_employee(emp_id:int, employee: schema.Employeeupdate, db:Session = Depeds(get_db)):
    db_employee = curd.update_employee(db,emp_id,employee)
    if db_employee is None:
        raise HTTPexception(status_code = 404 , detail ='not in the database')
    
    return db_employee

#delete an employee

@app.delete('/employees/{emp_id}', response_model=dict)
def delete_employee(emp_id:int, db:Session=Depeds(get_db)):
    employee = curd.delete_employee(db,emp_id)
    if employee is None:
        raise HTTPexception(status_code = 404, datail='not found')
    #return employee
    return {'detail':'deleted'}        
    



 