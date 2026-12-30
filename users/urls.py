from django.urls import path
from users.views import UserProfileView, PaymentListView, UserRegisterView


app_name = "users"

urlpatterns = [
    path("register/", UserRegisterView.as_view(), name="register"),
    path("profile/", UserProfileView.as_view(), name="profile"),
    path("payments/", PaymentListView.as_view(), name="payment_list"),

]
