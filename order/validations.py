from django.core.exceptions import ValidationError
import re


def phone_validator(value):
    pattern = re.compile(r"(^\+998|998|\d{2})\d{7}$")
    if not re.match(pattern,str(value)):
        raise ValidationError({"msg": "phone number is error"})
