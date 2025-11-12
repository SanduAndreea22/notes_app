from django import forms
from .models import Note, Tag
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


# 🧩 Formularul pentru notițe
class NoteForm(forms.ModelForm):
    tags = forms.ModelMultipleChoiceField(
        queryset=Tag.objects.all(),
        required=False,
        widget=forms.CheckboxSelectMultiple(attrs={
            'class': 'accent-indigo-600 scale-110 mr-2'
        })
    )

    class Meta:
        model = Note
        fields = ['title', 'content', 'tags', 'color', 'is_pinned']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'w-full rounded-xl px-3 py-2 border border-gray-300 focus:ring-2 focus:ring-indigo-400',
                'placeholder': 'Titlul notiței'
            }),
            'content': forms.Textarea(attrs={
                'rows': 8,
                'class': 'w-full rounded-xl px-3 py-2 border border-gray-300 focus:ring-2 focus:ring-indigo-400',
                'placeholder': 'Scrie conținutul aici...'
            }),
            'color': forms.TextInput(attrs={
                'type': 'color',
                'class': 'w-16 h-8 rounded-lg border shadow-sm cursor-pointer'
            }),
            'is_pinned': forms.CheckboxInput(attrs={
                'class': 'accent-indigo-600 scale-125'
            }),
        }


# 🧩 Formularul pentru tag-uri
class TagForm(forms.ModelForm):
    class Meta:
        model = Tag
        fields = ['name', 'color']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'w-full rounded-lg px-3 py-2 border border-gray-300 shadow-sm focus:ring-2 focus:ring-indigo-400',
                'placeholder': 'ex: important'
            }),
            'color': forms.TextInput(attrs={
                'type': 'color',
                'class': 'w-12 h-8 rounded-lg border shadow-sm cursor-pointer'
            }),
        }


# 🧩 Formularul pentru înregistrare utilizator
class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={
        'class': 'w-full rounded-xl px-3 py-2 border border-gray-300 focus:ring-2 focus:ring-indigo-400',
        'placeholder': 'ex: utilizator@email.com'
    }))

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'w-full rounded-xl px-3 py-2 border border-gray-300 focus:ring-2 focus:ring-indigo-400',
                'placeholder': 'Alege un nume de utilizator'
            }),
            'password1': forms.PasswordInput(attrs={
                'class': 'w-full rounded-xl px-3 py-2 border border-gray-300 focus:ring-2 focus:ring-indigo-400',
                'placeholder': 'Parolă'
            }),
            'password2': forms.PasswordInput(attrs={
                'class': 'w-full rounded-xl px-3 py-2 border border-gray-300 focus:ring-2 focus:ring-indigo-400',
                'placeholder': 'Confirmă parola'
            }),
        }
