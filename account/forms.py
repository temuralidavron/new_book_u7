from django import forms

from account.models import CustomUser, Profile


class CustomUserForm(forms.ModelForm):
    re_password = forms.CharField(widget=forms.PasswordInput(render_value=False,attrs={'class':'form-control'}))
    class Meta:
        model = CustomUser
        fields = [
            'username',
            'phone',
            'email',
            'age',
            'password',
            're_password',
        ]
        widgets = {
            'username': forms.TextInput(attrs={'class':'form-control'}),
            'phone': forms.TextInput(attrs={'class':'form-control'}),
            'email': forms.TextInput(attrs={'class':'form-control'}),
            'age': forms.TextInput(attrs={'class':'form-control'}),
            'password': forms.PasswordInput(attrs={'class':'form-control'}),

        }


    # def __init__(self, *args, **kwargs):
    #     super().__init__(*args, **kwargs)
    #     for field in self.fields:
    #         self.fields[field].widget.attrs['class'] = 'form-control'

    def clean(self):
        data=self.cleaned_data
        password = self.cleaned_data.get('password')
        re_password = self.cleaned_data.get('re_password')
        if password != re_password:
            raise forms.ValidationError("Passwords don't match")
        username = self.cleaned_data.get('username')
        user=CustomUser.objects.filter(username=username).first()
        if user:
            raise forms.ValidationError("Username already exists")
        phone_number = self.cleaned_data.get('phone')
        user_phone=CustomUser.objects.filter(phone=phone_number).first()
        if user_phone:
            raise forms.ValidationError("Phone number already exists")


        return data

    def save(self, commit=True):
        return CustomUser.objects.create_user(
            username=self.cleaned_data['username'],
            phone=self.cleaned_data['phone'],
            age=self.cleaned_data['age'],
            email=self.cleaned_data['email'],
            password=self.cleaned_data['password'],
        )



class LoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput(render_value=False))


class ForgetPasswordForm(forms.Form):
    email = forms.EmailField()


class DonePasswordForm(forms.Form):
    code = forms.CharField(widget=forms.PasswordInput(render_value=False))
    password = forms.CharField(widget=forms.PasswordInput(render_value=False))
    re_password = forms.CharField(widget=forms.PasswordInput(render_value=False))




class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = [
            'avatar',
            'bio'
        ]
        # widgets = {
        #     'avatar': forms.ImageField(),
        #     'bio': forms.TextInput(attrs={'class':'form-control'}),
        # }
    #
    # def __init__(self, *args, **kwargs):
    #     super().__init__(*args, **kwargs)
    #     for field in self.fields:
    #         self.fields[field].widget.attrs['class'] = 'form-control'