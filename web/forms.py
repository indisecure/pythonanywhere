from django import forms


class ContactForm(forms.Form):
    name = forms.CharField(
        max_length=120,
        widget=forms.TextInput(attrs={
            "class": "form-input",
            "placeholder": "Your full name",
        }),
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            "class": "form-input",
            "placeholder": "you@example.com",
        }),
    )
    subject = forms.CharField(
        max_length=200,
        widget=forms.TextInput(attrs={
            "class": "form-input",
            "placeholder": "How can we help?",
        }),
    )
    message = forms.CharField(
        widget=forms.Textarea(attrs={
            "class": "form-input form-textarea",
            "placeholder": "Write your message here...",
            "rows": 5,
        }),
    )