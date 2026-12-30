from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers

from users.models import Payment, User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "email", "phone", "city", "avatar"]
        read_only_fields = ["id"]


class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = [
            "id",
            "user",
            "payment_date",
            "course",
            "lesson",
            "amount",
            "payment_method",
        ]
        read_only_fields = ["id", "payment_date"]


class UserRegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        write_only=True, required=True, validators=[validate_password]
    )

    class Meta:
        model = User
        fields = ["id", "email", "password", "phone", "city", "avatar"]
        read_only_fields = ["id"]

    def validate_email(self, value):
        """Проверяем, что пользователь с таким email ещё не существует."""
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError(
                "Пользователь с таким email уже существует."
            )
        return value

    def create(self, validated_data):
        """Создаём пользователя с обработкой возможных ошибок."""
        password = validated_data.pop("password")
        try:
            user = User(**validated_data)
            user.set_password(password)
            user.save()
        except Exception as e:
            raise serializers.ValidationError(
                {"detail": f"Ошибка при создании пользователя: {str(e)}"}
            )
        return user