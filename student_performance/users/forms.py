from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import CustomUser, StudentProfile, TeacherProfile, ParentProfile


class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    usn = forms.CharField(required=False, help_text="Enter USN if student")
    user_type = forms.ChoiceField(
        choices=(
            ('student', 'Student'),
            ('teacher', 'Teacher'),
            ('parent', 'Parent'),
        ),
        widget=forms.RadioSelect,
        required=True,
    )

    class Meta:
        model = CustomUser
        fields = ('username', 'email', 'usn', 'user_type', 'password1', 'password2')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.usn = self.cleaned_data.get('usn')
        user_type = self.cleaned_data['user_type']
        if user_type == 'student':
            user.is_student = True
        elif user_type == 'teacher':
            user.is_teacher = True
        elif user_type == 'parent':
            user.is_parent = True
        if commit:
            user.save()
        return user


class LoginForm(AuthenticationForm):
    username = forms.EmailField(label="College Email / USN")
