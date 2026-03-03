from django import template

register = template.Library()

@register.filter
def lookup(dictionary, key):
    """
    Custom template filter to lookup values in a dictionary.
    Usage: {{ dictionary|lookup:key }}
    """
    if isinstance(dictionary, dict):
        return dictionary.get(key)
    return None