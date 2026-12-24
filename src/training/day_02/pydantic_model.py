#from pydantic import BaseModel
from pydantic import BaseModel, AwareDatetime, Field

class Employee(BaseModel):
    name:str
    age: int
    active: bool

emp=Employee(
    name="karthik",
    age=22,
    active=True
)
print(emp)
employee = Employee.model_validate({
    "name": "Karthik",
    "age": "Hello",
    "active": True
})
print(employee)
