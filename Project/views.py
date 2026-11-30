from django.shortcuts import render
from rest_framework import generics

# Create your views here.
from .models import Blog, Comment, Reply
from .serializers import BlogSerializer, CommentSerializer
from rest_framework.permissions import IsAuthenticated
from .permissions import BlogPermission, CommentPermission

class BlogListView(generics.ListCreateAPIView):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer
    permission_classes = [IsAuthenticated]
    filterset_fields = ['author__email', 'title']
    search_fields = ['title', 'content']
    ordering_fields = ['created_at', 'updated_at']
    
    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
class BlogDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer
    permission_classes = [IsAuthenticated,BlogPermission]

#comments 
class CommentListView(generics.ListCreateAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticated]
    filterset_fields = ['author__email', 'blog__title']
    search_fields = ['content']
    ordering_fields = ['created_at', 'updated_at']

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class CommentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticated,CommentPermission]


#REply

from .serializers import ReplySerializer
from .permissions import ReplyPermission
class ReplyListView(generics.ListCreateAPIView):
    queryset = Reply.objects.all()
    serializer_class = ReplySerializer
    filterset_fields = ['author__email', 'comment__content']
    search_fields = ['content']
    ordering_fields = ['created_at', 'updated_at']
    permission_classes = [IsAuthenticated]
    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class ReplyDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Reply.objects.all()
    serializer_class = ReplySerializer
    permission_classes = [IsAuthenticated,ReplyPermission]

   

#comments of a blog
from .serializers import Just_CommentSerializer
class Comments_For_A_Blog(generics.ListAPIView):
    serializer_class = Just_CommentSerializer
    permission_classes = [IsAuthenticated]
    filterset_fields = ['author__email', 'blog__title']
    search_fields = ['content']
    ordering_fields = ['created_at', 'updated_at']

    def get_queryset(self):
        blog_id = self.kwargs['blog_id']
        return Comment.objects.filter(blog__id=blog_id)

class Replies_For_A_Comment(generics.ListAPIView):
    serializer_class = ReplySerializer
    permission_classes = [IsAuthenticated]
    filterset_fields = ['author__email', 'comment__content']
    search_fields = ['content']
    ordering_fields = ['created_at', 'updated_at']
    def get_queryset(self):
        comment_id = self.kwargs['comment_id']
        return Reply.objects.filter(comment__id=comment_id,parent=None)



from .serializers import Nested_ReplySerializer
from django.shortcuts import get_object_or_404
class Add_A_Nested_Reply(generics.CreateAPIView):
    serializer_class = Nested_ReplySerializer
    queryset = Reply.objects.all()
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        parent_id = self.kwargs['parent_id']
        parent_reply = get_object_or_404(Reply, id=parent_id)
        comment = parent_reply.comment
        serializer.save(author=self.request.user, parent=parent_reply, comment=comment)


from .serializers import Nested_ReplySerializer2
class Reply_Er_Under_A_ALL_Nested_Reply(generics.ListAPIView):
    serializer_class = Nested_ReplySerializer2
    permission_classes = [IsAuthenticated]
    filterset_fields = ['author__email', 'parent__content']
    search_fields = ['content'] 
    ordering_fields = ['created_at', 'updated_at']

    def get_queryset(self):
        parent_id = self.kwargs['parent_id']
        return Reply.objects.filter(parent__id=parent_id)