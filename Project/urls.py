"""
URL configuration for Comment project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import include, path

from Project.views import Add_A_Nested_Reply, BlogDetailView, BlogListView, CommentDetailView, CommentListView, Comments_For_A_Blog, Replies_For_A_Comment, Reply_Er_Under_A_ALL_Nested_Reply, ReplyDetailView, ReplyListView
Add_A_Nested_Reply  
urlpatterns = [
  path('blog/', BlogListView.as_view(), name='blog-list'),
  path('blog/<int:pk>/', BlogDetailView.as_view(), name='blog-detail'),
  path('comment_with_replies/',CommentListView.as_view(), name='comment-list'),
  path('comment/<int:pk>/', CommentDetailView.as_view(), name='comment-detail'),
  path('reply/', ReplyListView.as_view(), name='reply-list'),
  path('reply/<int:pk>/', ReplyDetailView.as_view(), name='reply-detail'),
  path('blog/<int:blog_id>/comments/', Comments_For_A_Blog.as_view(), name='comment-list-for-blog'),
  path('Replies_For_A_Comment/<int:comment_id>/', Replies_For_A_Comment.as_view(), name='reply-list-for-comment'),
  path('add_nested_reply/<int:parent_id>/', Add_A_Nested_Reply.as_view(), name='add-nested-reply'),
  path('Replies_Of_A_Reply/<int:parent_id>/', Reply_Er_Under_A_ALL_Nested_Reply.as_view(), name='reply-list-for-reply')
]
