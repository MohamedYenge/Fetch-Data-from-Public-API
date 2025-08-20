from django import template

register = template.Library()

@register.filter
def get_range(value):
    """Create a range from 1 to value for pagination"""
    return range(1, value + 1)