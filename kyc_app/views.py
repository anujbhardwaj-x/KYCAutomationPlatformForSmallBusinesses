from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from .forms import DocumentUploadForm, AadhaarVerificationForm
from .vision_client import ocr_image_bytes
from .aadhaar_client import verify_aadhaar_number
from .csv_manager import save_record, get_user_record

def index(request):
    if request.user.is_authenticated:
        user_data = get_user_record(request.user.username)
        return render(request, 'dashboard.html', {'user_data': user_data})
    return render(request, 'index.html')

def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('aadhaar_verify')
    else:
        form = UserCreationForm()
    return render(request, 'signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect('index')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

@login_required
def aadhaar_verify(request):
    if request.method == 'POST':
        form = AadhaarVerificationForm(request.POST)
        if form.is_valid():
            aadhaar = form.cleaned_data['aadhaar_number']
            valid = verify_aadhaar_number(aadhaar)
            save_record(request.user.username, aadhaar, valid, "", "Verified" if valid else "Pending")
            return redirect('index')
    else:
        form = AadhaarVerificationForm()
    return render(request, 'aadhaar_verify.html', {'form': form})

@login_required
def upload_document(request):
    if request.method == 'POST':
        form = DocumentUploadForm(request.POST, request.FILES)
        if form.is_valid():
            image = form.cleaned_data['document']
            text = ocr_image_bytes(image.read())
            save_record(request.user.username, "", False, text, "Verified" if text else "Pending")
            return render(request, 'upload_result.html', {'text': text})
    else:
        form = DocumentUploadForm()
    return render(request, 'upload.html', {'form': form})
