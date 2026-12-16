from django import template

register = template.Library()


@register.filter
def format_elevation(value):
    if value is None:
        return "0 m"
    try:
        return f"{int(value):,} m"
    except (ValueError, TypeError):
        return value


@register.filter
def difficulty_color(value):
    colors = {
        'easy': 'easy',
        'moderate': 'moderate',
        'hard': 'hard',
    }
    return colors.get(value, 'moderate')


@register.filter
def status_color(value):
    colors = {
        'open': 'open',
        'caution': 'caution',
        'closed': 'closed',
    }
    return colors.get(value, 'open')
