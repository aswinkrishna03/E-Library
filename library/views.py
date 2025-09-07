from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from .models import Book, Review
from .forms import ReviewForm

# Redirect root URL (optional, if you want root → login)
def index(request):
    return redirect('login')

# Welcome page
def welcome(request):
    return render(request, 'library/welcome.html')

# Login page
def user_login(request):
    error = ''
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')  # Redirect to homepage after login
        else:
            error = 'Invalid username or password'
    return render(request, 'library/login.html', {'error': error})

# Homepage after login with search and availability
@login_required
def home(request):
    books = Book.objects.all()
    query = request.GET.get('q')  # search query
    if query:
        books = books.filter(title__icontains=query) | books.filter(author__icontains=query)
    return render(request, 'library/home.html', {'books': books})

# Book detail + reviews
@login_required
def book_detail(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    reviews = book.reviews.all()  # via related_name='reviews'

    if request.method == 'POST':
        form = ReviewForm(request.POST, request.FILES)
        if form.is_valid():
            review = form.save(commit=False)
            review.book = book
            review.user = request.user
            review.save()
            return redirect('book_detail', book_id=book.id)
    else:
        form = ReviewForm()

    return render(request, 'library/book_detail.html', {
        'book': book,
        'reviews': reviews,
        'form': form
    })
