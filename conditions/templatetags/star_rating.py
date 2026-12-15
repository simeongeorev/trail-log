from django import template
from django.utils.safestring import mark_safe

register = template.Library()


@register.filter
def rating_stars(rating: int):
    """Render a 1-5 rating as filled and empty stars."""
    if not rating:
        return mark_safe('')

    filled_stars = int(rating)
    empty_stars = 5 - filled_stars

    return mark_safe(
        f'<span class="rating-stars" title="{filled_stars} out of 5">'
        f'<span class="text-gold">{"\u2605" * filled_stars}</span>'
        f'<span class="text-muted">{"\u2606" * empty_stars}</span>'
        f'</span>'
    )
