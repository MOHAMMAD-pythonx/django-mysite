from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, Product

# ۱. شخصی‌سازی پنل مدیریت کاربران (برای نمایش شماره تلفن)
class CustomUserAdmin(UserAdmin):
    model = CustomUser
    fieldsets = UserAdmin.fieldsets + (
        ('اطلاعات اضافی', {'fields': ('phone_number','is_employee')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('اطلاعات اضافی', {'fields': ('phone_number','is_employee')}),
    )

admin.site.register(CustomUser, CustomUserAdmin)


class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "price", "tedad")
    list_filter = ("price", "tedad",)
    search_fields = ("name",)
admin.site.register(Product,ProductAdmin)

# Register your models here.
