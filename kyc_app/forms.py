from django import forms

class DocumentUploadForm(forms.Form):
    document = forms.ImageField(required=True)

class AadhaarVerificationForm(forms.Form):
    aadhaar_number = forms.CharField(max_length=12, required=True, label="Aadhaar Number")
