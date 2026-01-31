from django.urls import path
from . import views

urlpatterns = [
    path('books/', views.books, name='books'),
    path('reports/<slug:slug>/', views.reports, name= "reports"),
    path('post/<slug:slug>/', views.post, name="post-detail"),
    path('post/<slug:slug>/like', views.like_post, name='like-post'),
    path('post/<slug:slug>/unlike', views.unlike_post, name="unlike-post"),
    path('tag/<slug:slug>/', views.posts_by_tag, name="posts_by_tag"),
    path('favorite/<slug:slug>/', views.toggle_favorite, name='toggle-favorite'),
    path('favorites/', views.favorite_list, name='favorite-list'),
    path('tag/<int:tag_id>/', views.tag_detail, name='tag-detail'),
    path('comment/<slug:slug>/', views.add_comment, name='add-comment'),
    path('mahnilar/', views.mahnilar, name='mahnilar')
    ]