from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Collection, CartItem, Order
from .forms import ContactForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm

def buy_now(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if not request.user.is_authenticated:
        return redirect('login')
    if product.stock > 0:
        # Here you would create an order, reduce stock, etc.
        product.stock -= 1
        product.save()
        Order.objects.create(user=request.user, product=product, quantity=1, total_price=product.price, status='P')
        messages.success(request, f'Order placed for {product.name}!')
        return redirect('orders')
    else:
        messages.error(request, 'Sorry, this product is out of stock.')
        return redirect('shop')

def home(request):
    products = Product.objects.filter(featured=True)[:6]
    if not products.exists():
        products = Product.objects.all()[:6]  # Fallback to any products if no featured ones
    collections = Collection.objects.all()[:4]
    return render(request, 'home.html', {'products': products, 'collections': collections})

def shop(request):
    products = Product.objects.all()
    return render(request, 'shop.html', {'products':products})

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'product_detail.html', {'product':product})

@login_required
def cart_view(request):
    items = CartItem.objects.filter(user=request.user).select_related('product')
    total = sum(item.product.price * item.quantity for item in items)
    return render(request, 'cart.html', {'items':items,'total':total})

def add_to_cart(request, pk):
    if not request.user.is_authenticated:
        return redirect('login')
    product = get_object_or_404(Product, pk=pk)
    item, created = CartItem.objects.get_or_create(user=request.user, product=product)
    if not created:
        item.quantity += 1
        item.save()
    messages.success(request, 'Added to cart')
    return redirect('shop')

@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user).select_related('product')
    return render(request, 'orders.html', {'orders':orders})

def about(request):
    return render(request, 'about.html')

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thanks — your message was received.')
            return redirect('contact')
    else:
        form = ContactForm()
    return render(request, 'contact.html', {'form':form})

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username') or request.POST.get('email')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect(request.GET.get('next') or '/')
        messages.error(request, 'Invalid credentials')
    return render(request, 'login.html')

def logout_view(request):
    if request.method == 'POST':
        logout(request)
    return redirect('/')

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('/')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})

@login_required
def remove_from_cart(request, pk):
    item = get_object_or_404(CartItem, pk=pk, user=request.user)
    item.delete()
    messages.success(request, f'"{item.product.name}" removed from your cart.')
    return redirect('cart')
