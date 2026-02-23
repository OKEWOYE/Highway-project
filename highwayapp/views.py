from django.shortcuts import render

def home(request):
    return render(request, "highwayapp/index.html")
def index(request):
    return render(request, "highwayapp/index.html")
def masonry(request):
    return render(request, "highwayapp/masonry.html")
def grid(request):
    return render(request, "highwayapp/grid.html")
def about(request):
    return render(request, "highwayapp/about.html")
def blog(request):
    return render(request, "highwayapp/blog.html")
def single_post(request):
    return render(request, "highwayapp/single-post.html")