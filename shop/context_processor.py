from .cart import Cart
from .models import Footer

def cart(request):
    return {'cart': Cart(request)}

def footer():
    footer = Footer.objects.first()
    return {'footer': footer}