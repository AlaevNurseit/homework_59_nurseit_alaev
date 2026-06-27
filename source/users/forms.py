from django import forms

class LoginUserForm(forms.Form):
    username = forms.CharField(label="пользователь",
                               widget=forms.TextInput(attrs={'class': 'form-input'}))
    password = forms.CharField(label="пароль",
                               widget=forms.PasswordInput(attrs={'class': 'form-input'}) )