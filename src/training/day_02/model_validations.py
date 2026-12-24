from pydantic import BaseModel, AwareDatetime, Field, ValidationError, field_validator

class MeterReading(BaseModel):
    meter_id: str
    units: int = Field(ge=0)
    timestamp: AwareDatetime

#model_validate
data = {
    "meter_id": "M101",
    "units": 150,
    "timestamp": "2026-12-21T10:00:00+05:30"
}

reading = MeterReading.model_validate(data)

print(reading.units)  # 150

result = reading.model_dump()

print(type(result))  # <class 'dict'>

result = reading.model_dump_json()

print(type(result))  # <class 'str'>


'''
try:
    MeterReading.model_validate({
        "meter_id": "M101",
        "units": -50,
        "timestamp": "invalid"
    })

except ValidationError as e:
    print(e.errors())
'''



#Custom Validation


class Employee(BaseModel):
    name: str

    @field_validator("name")
    @classmethod
    def validate_name(cls, value: str) -> str:
        if value.lower() == "admin":
            raise ValueError("Reserved username")
        return value

Employee(name="Karthik")  # Accepted
#Employee(name="admin")    # Rejected
