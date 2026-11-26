from . models import Blog, Comment, Reply


from rest_framework.permissions import BasePermission, SAFE_METHODS


class BlogPermission(BasePermission):
    """
    Custom permission to allow only the author of a blog to edit or delete it.

    """
    def has_permission(self, request, view):
        # Allow any user to view the list of blogs or retrieve a specific blog
        if request.method in SAFE_METHODS:
            return True

        # Allow only authenticated users to create, update, or delete blogs
        return request.user and request.user.is_authenticated
    def has_object_permission(self, request, view, obj):
      
        return obj.author == request.user or request.user.is_superuser
class CommentPermission(BasePermission):
    

    def has_object_permission(self, request, view, obj):

    
        return obj.author == request.user or request.user.is_superuser



class ReplyPermission(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.author == request.user or request.user.is_superuser