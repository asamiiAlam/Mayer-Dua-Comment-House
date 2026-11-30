from .models import Blog, Comment, Reply


from rest_framework import serializers

class BlogSerializer(serializers.ModelSerializer):
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)
    author=serializers.ReadOnlyField(source='author.email')
    class Meta:
        model = Blog
        fields = ['id', 'title', 'content', 'created_at', 'updated_at','author']


class ReplySerializer(serializers.ModelSerializer):
    comment=serializers.PrimaryKeyRelatedField(queryset=Comment.objects.all())
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)
    author=serializers.ReadOnlyField(source='author.email')
    class Meta:
        model = Reply
        fields = ['id', 'content', 'created_at', 'updated_at', 'author', 'comment']



class CommentSerializer(serializers.ModelSerializer):
    replies=ReplySerializer(many=True, read_only=True)
    blog=serializers.PrimaryKeyRelatedField(queryset=Blog.objects.all())
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)
    author=serializers.ReadOnlyField(source='author.email')
           
    class Meta:
        model = Comment
        fields = ['id', 'content',  'blog','created_at', 'updated_at', 'author', 'replies']


class Just_CommentSerializer(serializers.ModelSerializer):
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)
    author=serializers.ReadOnlyField(source='author.email')
    class Meta:
        model = Comment
        fields = ['id', 'content',  'blog','created_at', 'updated_at', 'author']


#NEsted_reply_Seralizer
class Nested_ReplySerializer(serializers.ModelSerializer):
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)
    author=serializers.ReadOnlyField(source='author.email')
    parent=ReplySerializer(read_only=True)
    class Meta:
        model = Reply
        fields = ['id', 'content', 'created_at', 'updated_at', 'author','parent']


class Nested_ReplySerializer2(serializers.ModelSerializer):
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)
    author=serializers.ReadOnlyField(source='author.email')
    class Meta:
        model = Reply
        fields = ['id', 'content', 'created_at', 'updated_at', 'author','parent']