from django.contrib import admin

from users.models import Payment, User


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ("id", "email", "phone", "city")
    search_fields = ("email", "phone")


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "payment_date", "amount", "payment_method")
    list_filter = ("payment_method", "payment_date")
    search_fields = ("user__email",)
