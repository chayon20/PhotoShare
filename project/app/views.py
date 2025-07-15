from django.shortcuts import render,redirect
from .models import Student, Department, Profile, Course

# Create your views here.
def home(request):
    return render(request, 'app/home.html')


from django.shortcuts import render
from .forms import ContactForm, StudentForm

def contact_view(request):
    form = ContactForm()
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            # process form data
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']
            # send email or save to DB
    return render(request, "app/home.html", {"form": form})


def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student')  # Replace with your success page or student list
    else:
        form = StudentForm()
    return render(request, 'app/student.html', {'form': form})