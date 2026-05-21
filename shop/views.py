from django.shortcuts import render, get_object_or_404, redirect
from .models import Product
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError


def index(request):
    products = Product.objects.order_by('-id')[:3]
    return render(request, 'index.html', {'products': products})

def catalog(request):
    products = Product.objects.all()
    error = None

    q = request.GET.get('q')
    if q:
        products = products.filter(title__icontains=q)

    category = request.GET.get('category')
    if category:
        products = products.filter(category=category)

    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')

    if min_price and float(min_price) < 0:
        error = "Минимальная цена не может быть отрицательной."
    if max_price and float(max_price) < 0:
        error = "Максимальная цена не может быть отрицательной."

    if min_price and max_price:
        if float(min_price) > float(max_price):
            error = "Минимальная цена должна быть меньше или равна максимальной."

    if not error:
        if min_price:
            products = products.filter(price__gte=min_price)
        if max_price:
            products = products.filter(price__lte=max_price)

    sort = request.GET.get('sort')
    if sort == 'price_asc':
        products = products.order_by('price')
    elif sort == 'price_desc':
        products = products.order_by('-price')
    elif sort == 'alpha_asc':
        products = products.order_by('title')
    elif sort == 'alpha_desc':
        products = products.order_by('-title')

    categories = Product.objects.values_list('category', flat=True).distinct()

    return render(request, 'catalog.html', {
        'products': products,
        'categories': categories,
        'error': error,
    })

def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    return render(request, 'product.html', {'product': product})

def register(request):
    error = None

    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        if password1 != password2:
            error = "Пароли не совпадают."
        elif User.objects.filter(username=username).exists():
            error = "Пользователь с таким именем уже существует."
        elif User.objects.filter(email=email).exists():
            error = "Пользователь с таким email уже существует."
        else:
            # try:
            #     validate_password(password1)
            # except ValidationError as e:
            #     error = e.messages[0]
            #     return render(request, 'register.html', {'error': error})
            try:
                validate_password(password1)
            except ValidationError as e:
                msg = e.messages[0]
                translations = {
                    "This password is too short. It must contain at least 8 characters.": "Пароль слишком короткий. Минимум 8 символов.",
                    "This password is too common.": "Пароль слишком простой. Придумайте более сложный.",
                    "This password is entirely numeric.": "Пароль не может состоять только из цифр.",
                    "The password is too similar to the username.": "Пароль слишком похож на имя пользователя.",
                }

                error = translations.get(msg, "Пароль не подходит. Попробуйте другой.")
                return render(request, 'register.html', {'error': error})

            user = User.objects.create_user(username=username, email=email, password=password1)
            login(request, user)
            return redirect('index')

    return render(request, 'register.html', {'error': error})

def login_view(request):
    error = None

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('index')
        else:
            error = "Неверное имя пользователя или пароль."

    return render(request, 'login.html', {'error': error})

def logout_view(request):
    logout(request)
    return redirect('index')

@login_required
def profile(request):
    return render(request, 'profile.html')

