from django import template

register = template.Library()

@register.inclusion_tag('weather/day_card.html')
def day_card_tag(weather):
    """
    Функция, которая получает имя и возвращает словарь для шаблона
    """
    
    return {'weather': weather}