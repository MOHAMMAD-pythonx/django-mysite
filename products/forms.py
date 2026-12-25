from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Product, CustomUser

# ۱. فرم مخصوص ثبت‌نام کاربر جدید (با اضافه کردن شماره موبایل)
class CustomerSignUpForm(UserCreationForm):
    # اضافه کردن فیلد شماره تلفن به فرم ثبت‌نام
    phone_number = forms.CharField(
        max_length=11, 
        label="شماره موبایل",
        widget=forms.TextInput(attrs={'placeholder': 'مثلا 09123456789'})
    )

    class Meta(UserCreationForm.Meta):
        model = CustomUser
        # ترکیب فیلدهای پیش‌فرض UserCreationForm با فیلد شماره موبایل
        fields = UserCreationForm.Meta.fields + ('phone_number',)


# ۲. فرم مخصوص ساخت و ویرایش محصولات
class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ["name", "price", "tozih", "tedad"]


# ۳. فرم مخصوص ویرایش اطلاعات پروفایل (کاربر موجود)
class UserProfileForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        # کاربر فقط می‌تواند این فیلدها را در پروفایل خود ویرایش کند
        fields = ['username', 'phone_number']
        # اضافه کردن کلاس CSS برای هماهنگی با ظاهر سایت (Bootstrap)
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control'}),
        }
