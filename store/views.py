from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Book, Category

SESSION_CART_KEY = 'store_cart'

def get_cart_data(request):
    cart = request.session.get(SESSION_CART_KEY, {})
    # cart is a dict of {str(book_id): {'quantity': int, 'price': float, 'title': str}}
    total_price = sum(item['price'] * item['quantity'] for item in cart.values())
    total_items = sum(item['quantity'] for item in cart.values())
    return cart, total_price, total_items

def home(request, category_slug=None):
    category = None
    categories = Category.objects.all()
    books = Book.objects.all()
    
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        books = books.filter(category=category)
        
    _, _, total_items = get_cart_data(request)
    
    return render(request, 'store/home.html', {
        'category': category,
        'categories': categories,
        'books': books,
        'cart_items_count': total_items,
    })

def book_detail(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    _, _, total_items = get_cart_data(request)
    return render(request, 'store/detail.html', {
        'book': book,
        'cart_items_count': total_items,
    })

def add_to_cart(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    cart = request.session.get(SESSION_CART_KEY, {})
    
    book_id_str = str(book.id)
    if book_id_str in cart:
        cart[book_id_str]['quantity'] += 1
    else:
        cart[book_id_str] = {
            'title': book.title,
            'price': float(book.price),
            'quantity': 1,
            'cover_image_url': book.cover_image_url,
            'ai_summary': book.ai_summary
        }
        
    request.session[SESSION_CART_KEY] = cart
    messages.success(request, f"Added {book.title} to your cart.")
    return redirect('store:home')

def remove_from_cart(request, book_id):
    cart = request.session.get(SESSION_CART_KEY, {})
    book_id_str = str(book_id)
    
    if book_id_str in cart:
        del cart[book_id_str]
        request.session[SESSION_CART_KEY] = cart
        messages.success(request, "Item removed from cart.")
        
    return redirect('store:cart_view')

def cart_view(request):
    cart, total_price, total_items = get_cart_data(request)
    return render(request, 'store/cart.html', {
        'cart': cart,
        'total_price': total_price,
        'cart_items_count': total_items,
    })

def checkout_mock(request):
    if request.method == 'POST':
        # Clear cart and show success
        request.session[SESSION_CART_KEY] = {}
        messages.success(request, "Order successfully placed! Thank you for shopping with us.")
        return redirect('store:home')
    
    cart, total_price, total_items = get_cart_data(request)
    if total_items == 0:
        messages.warning(request, "Your cart is empty.")
        return redirect('store:home')
        
    return render(request, 'store/checkout.html', {
        'total_price': total_price,
        'cart_items_count': total_items,
    })
