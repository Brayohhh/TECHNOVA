from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.db import transaction

from .models import Member


class MemberRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    admission_number = forms.CharField(max_length=30)
    course = forms.CharField(max_length=100)
    phone = forms.CharField(max_length=20)

    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'password1',
            'password2',
        ]

    def clean_admission_number(self):
        admission = self.cleaned_data['admission_number']
        if Member.objects.filter(admission_number=admission).exists():
            raise forms.ValidationError(
                "This admission number is already registered."
            )
        return admission

    @transaction.atomic
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']

        if commit:
            user.save()
            Member.objects.create(
                user=user,
                admission_number=self.cleaned_data['admission_number'],
                course=self.cleaned_data['course'],
                phone=self.cleaned_data['phone'],
                role='member',
            )

        return user
def __init__(self, *args, **kwargs):
    super().__init__(*args, **kwargs)

    for field in self.fields.values():
        field.widget.attrs.update({
            'class': 'form-control',
            'placeholder': field.label,
        })