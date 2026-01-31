from django.shortcuts import render
from django.db.models import Q 
from .models import Category, Post, Author, Book, Report, Tag, Favorite, About, Comment, Mahni
from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required

def get_author(user):
    qs = Author.objects.filter(user=user)
    if qs.exists():
        return qs[0]
    return None

def homepage (request):
    categories = Category.objects.all()[0:3]
    featured = Post.objects.filter(featured=True)
    latest = Post.objects.order_by('-timestamp')[0:3]
    context= {
        'object_list': featured,
        'latest': latest,
        'categories':categories,
    }
    return render(request, 'homepage.html',context)

def post (request,slug):
    post = Post.objects.get(slug = slug)
    latest = Post.objects.order_by('-timestamp')[:3]
    reports = post.reports.all()
    comments = post.comments.filter(active = True)
    post.views += 1
    post.save()

    if request.method == "POST":
        if request.user.is_authenticated:
            post.read_by.add(request.user)
            content = request.POST.get("content")
            if content:
                Comment.objects.create(
                    post = post,
                    user = request.user,
                    content = content,
                ) 


    context = {
        'post': post,
        'latest': latest,
        'reports': reports,
        'comments': comments,
    }
    return render(request, 'post.html', context)

def about (request):
    return render(request, 'about_page.html')

def search(request):
    queryset = Post.objects.all()
    query = request.GET.get('q')
    if query:
        queryset = queryset.filter(
            Q(title__icontains=query) |
            Q(overview__icontains=query)
        ).distinct()
    context = {
        'object_list': queryset
    }
    return render(request, 'search_bar.html', context)


def postlist (request,slug):
    category = Category.objects.get(slug = slug)
    posts = Post.objects.filter(categories__in=[category])

    context = {
        'posts': posts,
        'category': category,
    }
    return render(request, 'post_list.html', context)

def allposts(request):
    posts = Post.objects.order_by('-timestamp')

    context = {
        'posts': posts,
    }
    return render(request, 'all_posts.html', context)


def books(request):
    books = Book.objects.all()

    return render(request, 'books.html', {'books': books})


def reports(request, slug):
    post = get_object_or_404(Post, slug = slug)

    if not request.user.is_authenticated:
        return redirect('post', slug = slug)
    if request.method == "POST":
        reason = request.POST.get("reason")
        if not Report.objects.filter(post = post, user = request.user).exists():
            Report.objects.create(post = post, user = request.user, reason = reason)

        return redirect('post', slug = slug)
    return redirect('post', slug = slug)


@login_required

def like_post(request, slug):
    post = get_object_or_404(Post, slug = slug)

    if request.user in post.likes.all():
        post.likes.remove(request.user)

    else:
        post.likes.add(request.user)

        if request.user in post.unlikes.all():
            post.unlikes.remove(request.user)

    return redirect('post-detail', slug = slug)

@login_required

def unlike_post(request, slug):
    post = get_object_or_404(Post, slug = slug)

    if request.user in post.unlikes.all():
        post.unlikes.remove(request.user)

    else:
        post.unlikes.add(request.user)

        if request.user in post.likes.all():
            post.likes.remove(request.user)

    return redirect('post-detail', slug = slug)            

def posts_by_tag(request, slug):
    tag = Tag.objects.get(slug = slug)
    posts = tag.posts.all()

    return render(request, 'posts_by_tag.html', {"posts": posts, "tag": tag})

@login_required

def toggle_favorite(request, slug):
    post = get_object_or_404(Post, slug = slug)
    favorite_qs = Favorite.objects.filter(post = post, user = request.user)

    if favorite_qs.exists():
        favorite_qs.delete()

    else:
        Favorite.objects.create(post = post, user = request.user)

    return redirect('post', slug = slug)

@login_required

def favorite_list():
    user_favorites = Favorite.objects.filter(user = request.user)
    return render(request, 'favorites.html', {"favorites": user_favorites})


def about(request):
    about_data = About.objects.first()
    return render(request, 'about_page.html', {'about': about_data})


def tag_detail(request, tag_id):
    tag = get_object_or_404(Tag, id = tag_id)

    posts = Post.objects.filter(tags = tag)

    return render(request, 'post_list.html', {'posts': posts, 'tag': tag})


def add_comment(request, slug):
    return redirect('post', slug = slug)


def mahnilar(request):
    mahnilar = Mahni.objects.all()

    return render(request, 'mahnilar.html', {"mahnilar": mahnilar})