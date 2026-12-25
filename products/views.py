from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from . models import Product
from . forms import ProductForm
from django.core.exceptions import PermissionDenied
from . forms import CustomerSignUpForm
from django.contrib import messages
from django.core.paginator import Paginator
from .forms import UserProfileForm


def employee_required(view_func):
    def _wrapped_view(request, *args, **kwargs):
        if request.user.is_authenticated and request.user.is_employee:
            return view_func(request, *args, **kwargs)
        else:
            # اگر کاربر لاگین نبود یا کارمند نبود، ارور ۴۰۳ (عدم دسترسی) بده
            raise PermissionDenied
    return _wrapped_view


def signup_view(request):
    if request.method == 'POST':
        form = CustomerSignUpForm(request.POST)
        if form.is_valid():
            user = form.save() # ذخیره کاربر جدید در دیتابیس
            username = user.username
            messages.success(request, f'حساب کاربری {username} با موفقیت ساخته شد! حالا می‌توانید وارد شوید.')
            return redirect('login') # کاربر را به صفحه لاگین می‌فرستیم
        else:
            messages.error(request, 'لطفاً اطلاعات را به درستی وارد کنید.')
    else:
        form = CustomerSignUpForm()
    
    return render(request, 'products/signup.html', {'form': form})


def product_list (request):
    query = request.GET.get('q')
    sort = request.GET.get('sort')
    if query:
        products_queryset = Product.objects.filter(name__icontains=query)
    else:
        products_queryset = Product.objects.all()

    if sort == 'price_asc':
        products_queryset = products_queryset.order_by('price')
    elif sort == 'price_desc':
        products_queryset = products_queryset.order_by('-price')
    elif sort == 'newest':
        products_queryset = products_queryset.order_by('-id')

    paginator = Paginator(products_queryset, 4)
    page_number = request.GET.get('page')
    products = paginator.get_page(page_number)
    return render(request,'products/home.html', {'products': products})



@employee_required
def add_product(request):
    if request.method == "POST" :
        form = ProductForm(request.POST)
        if form.is_valid() :
            form.save()
        return redirect ("product_list")
    else:
        form = ProductForm()
    return render (request,'products/add_product.html',{"form":form})

@employee_required
def edit_product(request, pk):
    product=get_object_or_404(Product , pk=pk)
    if request.method == "POST" :
        form = ProductForm(request.POST , instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, "محصول با موفقیت ویرایش شد")
            return redirect("product_list")
        else:
            messages.error(request,'خطا در ویرایش محصول')
    else:
        form = ProductForm(instance=product)

    return render (request, 'products/add_product.html', {'form': form, 'is_edit': True})
@employee_required
def delete_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete()
        messages.success(request, 'محصول با موفقیت حذف شد.')
        return redirect('product_list')
    # اگر درخواست POST نبود (مثلا کاربر مستقیم آدرس را زد)، او را به لیست برگردان
    return redirect('product_list')
@employee_required
def update_tedad(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        new_quantity = request.POST.get('quantity')
        if new_quantity is not None:
            try:
                product.tedad = int(new_quantity)
                product.save()
                messages.success(request,f'موجودی {product.name} بروز شد')
            except ValueError:
                messages.error(request, 'لطفا یک عدد معتبر وارد کنید')
        return redirect('product_list')
    return redirect('product_list')



@login_required
def profile_view(request):
    # گرفتن کاربر فعلی که وارد شده است
    karbar_e_fali = request.user 
    
    if request.method == 'POST':
        # اگر کاربر فرم را پر کرد و دکمه ذخیره را زد
        form = UserProfileForm(request.POST, instance=karbar_e_fali)
        if form.is_valid():
            form.save()
            messages.success(request, 'اطلاعات پروفایل شما با موفقیت ذخیره شد.')
            return redirect('profile') # دوباره به صفحه پروفایل می‌رود تا تغییرات را ببیند
        else:
            messages.error(request, 'خطایی در ذخیره اطلاعات وجود دارد.')
    else:
        # اگر فقط صفحه را باز کرد، اطلاعات فعلی کاربر را در فرم نشان بده
        form = UserProfileForm(instance=karbar_e_fali)
    
    return render(request, 'products/profile.html', {'form': form})
