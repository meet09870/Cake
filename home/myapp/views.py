from django.shortcuts import render,HttpResponse
from myapp.models import Contact
from myapp.models import Blog
from .models import Products
# Create your views here.
def index(request):
    return render(request,'index.html')
    # return HttpResponse("this home page")

def about(request):
     return render(request,'about.html')
    #  return HttpResponse("this about page")

def blog(request):
    blogs = Blog.objects.all()  # fetch all blog posts
    return render(request, 'blog.html', {'blogs': blogs})

def singleblog(request, id):
    blog = Blog.objects.get(id=id)
    return render(request, 'singleblog.html', {'blog': blog})


def product(request):
    products = Products.objects.all()
    return render(request, 'product.html', {'products': products})


def contact(request):
    if request.method == "POST":
        Name = request.POST.get('Name')
        Email = request.POST.get('Email')
        subject = request.POST.get('Subject')  # Match field name in form

        Contact.objects.create(
            Name=Name,
            Email=Email,
            subject=subject,
        )

    return render(request, 'contact.html')


