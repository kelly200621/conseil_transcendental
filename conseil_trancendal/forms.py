from django import forms

from .models import ContactMessage


class ContactMessageForm(forms.ModelForm):
    consent = forms.BooleanField(required=True, label="Consentement")

    class Meta:
        model = ContactMessage
        fields = ["full_name", "email", "phone", "subject", "message", "consent"]
        widgets = {
            "full_name": forms.TextInput(attrs={"placeholder": "Votre nom et prénom", "autocomplete": "name"}),
            "email": forms.EmailInput(attrs={"placeholder": "exemple@domaine.com", "autocomplete": "email"}),
            "phone": forms.TelInput(attrs={"placeholder": "+243 …", "autocomplete": "tel"}),
            "subject": forms.Select(choices=[
                ("", "Sélectionnez le sujet de votre message"),
                ("Formation", "Formation"),
                ("Mentorat", "Mentorat"),
                ("Partenariat", "Partenariat"),
                ("Autre demande", "Autre demande"),
            ]),
            "message": forms.Textarea(attrs={"placeholder": "Écrivez votre message ici…", "rows": 5}),
        }

    def clean_subject(self):
        subject = self.cleaned_data["subject"]
        if not subject:
            raise forms.ValidationError("Choisissez un sujet.")
        return subject
