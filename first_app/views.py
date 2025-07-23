from django.shortcuts import render, redirect
from .models import PostModel
from .forms import PostForm

# Create your views here.
def home(request):
    item = PostModel.objects.all()
    return render(request,'home.html',{'items' : item})

def post(request):
    if request.method == 'POST':
        form = PostForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')  # optional redirect
    else:
        form = PostForm()
    return render(request,'post.html',{'form' : form })