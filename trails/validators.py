from django.core.exceptions import ValidationError


def validate_positive_distance(value):
    if value <= 0:
        raise ValidationError("Distance has to be more than 0 km.")