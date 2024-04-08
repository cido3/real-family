"""ecomsite URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

from shop import views

urlpatterns = [
    path('jet/', include('jet.urls', 'jet')),
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('<int:id>/', views.detail, name='detail'),
    path('check/', views.checkout, name="checkout"),
    path('cart/', views.cart, name="cart"),
    #path('login/', views.login, name="login"),
    #path('logout/', views.logoutuser, name="logout"),
    #path('signup/', views.signup, name="signup"),
    path('update_item/', views.updateItem, name="update_item"),
    path('cart_item/', views.cart_item, name="cart_item"),
    path('update_cart/', views.update_cart, name="update_cart"),
    path('process_order/', views.processOrder, name="process_order"),
    path('blogs/', views.blog, name="blog"),
    path('blogs/<int:id>/', views.single_blog, name="single_blog"),
    path('contacts/', views.contacts, name="contacts"),
    path('about/', views.about, name="about"),
    path('faq/', views.faq, name="faq"),
    path('404/', views.not_found, name="404"),
    path('products/', views.products, name="products"),
    path('checkout/', views.check, name="check"),
    path('orders/', views.user_Orders, name="orders"),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) 

handler404 = 'shop.views.not_found'
 
