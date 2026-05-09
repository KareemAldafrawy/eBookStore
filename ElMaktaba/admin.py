from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, Address, Category, Book, Coupon, Cart, CartItem, Order, OrderItem

# Register Custom User
admin.site.register(CustomUser, UserAdmin)

# Register Basic Models
admin.site.register(Address)
admin.site.register(Category)
admin.site.register(Coupon)

# Register Models with custom admin displays for better tracking
@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'price', 'stock_quantity')
    search_fields = ('title', 'author', 'isbn')
    list_filter = ('category',)

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'status', 'total_price', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('user__username', 'id')

admin.site.register(Cart)
admin.site.register(CartItem)
admin.site.register(OrderItem)