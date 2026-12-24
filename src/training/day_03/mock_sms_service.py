from unittest.mock import Mock

sms_service = Mock()

sms_service.send.return_value = True

result = sms_service.send(
    "+919876543210",
    "Your OTP is 123456"
)

print(result)