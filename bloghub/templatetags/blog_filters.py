from django import template

register = template.Library()

@register.filter
def split(value, arg):
    """Split a string by the given delimiter"""
    if value:
        return value.split(arg)
    return []

@register.filter
def wordcount(value):
    """Count words in a string"""
    if value:
        return len(value.split())
    return 0
