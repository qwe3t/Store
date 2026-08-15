from django.contrib.auth import authenticate
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from rest_framework.authtoken.models import Token

from .models import User


class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        user = authenticate(email=attrs['email'], password=attrs['password'])

        if not user:
            raise serializers.ValidationError('Неверный email или пароль')

        token, _ = Token.objects.get_or_create(user=user)
        return {'token': token.key, 'email': user.email}


class RegisterSerializers(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('email', 'phone_number', 'avatar', 'date_of_birth', 'password', 'password2', 'first_name', 'last_name')

    def validate(self, attrs):
        if attrs.get('password') != attrs.get('password2'):
            raise serializers.ValidationError('Пароли не совпадают')
        return attrs

    def create(self, validated_data):
        password = validated_data.pop('password')
        validated_data.pop('password2')
        email = validated_data.pop('email')
        return User.objects.create_user(email=email, password=password, **validated_data)


class ProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('email', 'phone_number', 'avatar', 'first_name', 'last_name')
        read_only_fields = ('email',)


class ChangePasswordSerializer(serializers.Serializer):
    old_password = serializers.CharField(write_only=True)
    new_password = serializers.CharField(write_only=True, validators=[validate_password])

    def validate(self, attrs: dict):
        user = self.context['request'].user
        if not user.check_password(attrs.get('old_password')):
            raise serializers.ValidationError('Старый пароль неверен')
        if attrs.get('old_password') == attrs.get('new_password'):
            raise serializers.ValidationError('Новый пароль не должен совпадать со старым')

        return attrs

    def save(self, **kwargs):
        user: User = self.context['request'].user
        user.set_password(self.validated_data['new_password'])
        user.save()
        return user


class DeactivateSerializer(serializers.Serializer):
    confirm = serializers.BooleanField()


class SendOTPSerializer(serializers.Serializer):
    email = serializers.EmailField()


class VeryfyOTPSerializer(serializers.Serializer):
    email = serializers.EmailField()
    code = serializers.CharField(min_length=6, max_length=6)


class ResetPasswordSerializer(serializers.Serializer):
    email = serializers.EmailField()
    code = serializers.CharField(min_length=6, max_length=6)
    new_password = serializers.CharField(min_length=8)


class SendRegisterOTPSerializer(serializers.Serializer):
    email = serializers.EmailField()


class VeryfyRegisterOTPSerializer(serializers.Serializer):
    email = serializers.EmailField()
    code = serializers.CharField(min_length=6, max_length=6)


class RegisterSerializer(serializers.Serializer):
    email = serializers.EmailField()
    code = serializers.CharField(min_length=6, max_length=6)
    new_password = serializers.CharField(min_length=8)