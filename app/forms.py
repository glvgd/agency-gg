from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from phonenumber_field.formfields import PhoneNumberField
from . import models

User = get_user_model()

class RegisterForm(UserCreationForm):
    email = forms.EmailField()
    avatar = forms.ImageField(required=False)
    
    class Meta:
        model = models.CustomUser
        fields = ['username', 'email', 'avatar', 'password1', 'password2']
        labels = {
            'username': 'Имя пользователя',
        }
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'user123'
            }),
        }
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        self.fields['email'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'user123@example.com'
        })
        self.fields['email'].label = 'Электронная почта'
        
        self.fields['avatar'].widget.attrs.update({
            'class': 'form-control-file',
            'accept': 'images/*'
        })
        self.fields['avatar'].label = 'Аватар'
        
        self.fields['password1'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': '*******'
        })
        self.fields['password1'].label = 'Пароль'
        
        self.fields['password2'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': '*******'
        })
        self.fields['password2'].label = 'Подтверждение пароля'
        
class FeedbackForm(forms.ModelForm):
    phone = PhoneNumberField(
        region='RU',
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': '+7 (999) 123-45-67'
        })
    )
    
    class Meta:
        model = models.FeedBack
        fields = ['name', 'email', 'phone', 'text']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Иван Иванов'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'example@mail.com'
            }),
            'text': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Ваше сообщение...'
            }),
        }
        labels = {
            'name': 'Ваше имя *',
            'email': 'Email *',
            'phone': 'Телефон',
            'text': 'Сообщение *',
        }
        
class ProfileEditForm(UserChangeForm):
    password = None
    
    email = forms.EmailField(required=True)

    class Meta:
        model = models.CustomUser
        fields = ['username', 'email', 'phone', 'avatar']
        labels = {
            'username': 'Имя пользователя',
            'phone': 'Номер телефона',
            'avatar': 'Аватар',
        }
        widgets = {
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+7 (XXX) XXX XX-XX'
            }),
            'avatar': forms.FileInput(attrs={
                'class': 'form-control-file',
                'accept': 'images/*'
            })
        }
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        self.fields['email'].label = 'Электронная почта'
        self.fields['avatar'].label = 'Аватар'
        
    
class PostsForms(forms.ModelForm):
    class Meta:
        model = models.Posts
        fields = '__all__'

class OwnerForm(forms.ModelForm):
    class Meta:
        model = models.Owner
        fields = '__all__'
        widgets = {
            'address': forms.Textarea(attrs={'rows': 3}),
        }

class PropertyForm(forms.ModelForm):
    class Meta:
        model = models.Property
        fields = '__all__'
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }

class PropertyInspectionForm(forms.ModelForm):
    class Meta:
        model = models.PropertyInspection
        fields = '__all__'
        widgets = {
            'condition': forms.Textarea(attrs={'rows': 4}),
            'notes': forms.Textarea(attrs={'rows': 3}),
        }

class PropertyViewingForm(forms.ModelForm):
    class Meta:
        model = models.PropertyViewing
        fields = '__all__'
        widgets = {
            'viewing_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'notes': forms.Textarea(attrs={'rows': 3}),
        }

class ContractForm(forms.ModelForm):
    class Meta:
        model = models.Contract
        fields = '__all__'
        widgets = {
            'contract_date': forms.DateInput(attrs={'type': 'date'}),
        }