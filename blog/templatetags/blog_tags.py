from django import template
from blog.models import Category

register = template.Library()

@register.simple_tag()
def sorters_blog():

    sorters={
        '-views':'Most viewed!',
        'views':'Least viewed!',
        '-title':'Z-A',
        'title':'A-Z',
        'created_time':'Old Cinema',
        '-created_time':'New Cinema',

    }
    return sorters