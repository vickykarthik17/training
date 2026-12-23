from typing import NewType

EmployeeId = NewType("EmployeeId", int)
DepartmentId = NewType("DepartmentId", int)


def assign_employee(
    employee: EmployeeId,
    department: DepartmentId
) -> None:
    print(f"Employee {employee} assigned to department {department}")


emp = EmployeeId(101)
dept = DepartmentId(501)

assign_employee(emp, dept)

print(type(emp))
print(type(dept))



from enum import Enum
from typing import assert_never


class PaymentStatus(Enum):
    SUCCESS = "success"
    FAILED = "failed"
    PENDING = "pending"
    REFUNDED="refunded"


def payment_message(status: PaymentStatus) -> str:
    match status:
        case PaymentStatus.SUCCESS:
            return "Payment successful"

        case PaymentStatus.FAILED:
            return "Payment failed"

        case PaymentStatus.PENDING:
            return "Payment processing"

        case _:
            assert_never(status)


print(payment_message(PaymentStatus.SUCCESS))
print(payment_message(PaymentStatus.FAILED))
print(payment_message(PaymentStatus.PENDING))