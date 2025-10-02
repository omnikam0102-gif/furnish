from django import template
from django.templatetags.static import static

register = template.Library()

@register.filter
def default_image(image_field, placeholder_path):
    """
    Returns the image URL if it exists, otherwise a static placeholder.
    Usage: {{ obj.image|default_image:'images/placeholder.jpg' }}
    """
    try:
        if image_field and hasattr(image_field, 'url'):
            return image_field.url
    except Exception:
        pass
    return static(placeholder_path)
