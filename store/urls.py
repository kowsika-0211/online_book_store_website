from django.urls import path
from . import views

app_name = 'store'

urlpatterns = [
    path('', views.home, name='home'),
    path('category/<slug:category_slug>/', views.home, name='category_list'),
    path('book/<int:book_id>/', views.book_detail, name='book_detail'),
    path('cart/', views.cart_view, name='cart_view'),
    path('add-to-cart/<int:book_id>/', views.add_to_cart, name='add_to_cart'),
    path('remove-from-cart/<int:book_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('checkout/', views.checkout_mock, name='checkout_mock'),
]
