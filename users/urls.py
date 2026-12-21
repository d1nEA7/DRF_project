from django.urls import path

from users.views import PaymentListView, UserProfileView

app_name = "users"

urlpatterns = [
    path("profile/", UserProfileView.as_view(), name="profile"),
    path("payments/", PaymentListView.as_view(), name="payment_list"),
]
