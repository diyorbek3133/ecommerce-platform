from django.core.exceptions import ValidationError
import re

def validate_password(value):
    pattern = re.compile(r"\S{8,}")
    if not pattern.match(str(value)):
        raise ValidationError({"msg": "password at least 8 characters"})
    
def validate_email(value):
    pattern = re.compile(r"\w+@gmail.com")

    if not pattern.match(value):
        raise ValidationError({"msg": "email is not valid"})
    