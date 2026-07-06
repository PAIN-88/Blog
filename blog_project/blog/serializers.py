from rest_framework import serializers
from django.contrib.auth.models import User
from.models import Category,Post,Comment

class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField(max_length = 150)
    email = serializers.EmailField()
    password = serializers.CharField(min_length=8, write_only=True)

    def validate_username(self,value):
        if User.objects.filter(username = value).exists():
            raise serializers.ValidationError("Username already exist!")
        return value
    def validate_email(self,value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("Email already exist!")
        return value
    
    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user

class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only = True)

    


class UserSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only = True)
    username = serializers.CharField(max_length=150)
    email = serializers.EmailField()


class CategorySerializer(serializers.Serializer):
    id=serializers.IntegerField(read_only=True)
    name = serializers.CharField(max_length = 100)
    slug = serializers.SlugField()

class PostSerializer(serializers.Serializer):
    id=serializers.IntegerField(read_only=True)
    title = serializers.CharField(max_length=255)
    slug=serializers.SlugField(read_only=True)
    content  = serializers.CharField()
    featured_image = serializers.ImageField(required = False, allow_null=True)
    author=UserSerializer(read_only=True)
    category = CategorySerializer(read_only=True)
    category_id= serializers.IntegerField(write_only=True)
    is_published = serializers.BooleanField(default=True)
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)

    def create(self, validated_data):
        category_id = validated_data.pop('category_id')

        try:
            category = Category.objects.get(id=category_id)
        except Category.DoesNotExist:
            raise serializers.ValidationError("Category nhi mila")
        
        slug = validated_data['title'].lower().replace('','-')

        post = Post.objects.create(
            category=category,
            slug=slug,
            **validated_data

        )
        return post
    
    def update(self, instance, validate_data):

        instance.title = validate_data.get('title',instance.title)
        instance.content = validate_data.get('content',instance.content)
        instance.is_published = validate_data.get('is_published', instance.is_published)
        instance.featured_image = validate_data.get('featured_image', instance.featured_image)

        if 'category_id' in validate_data:
            try:
                instance.category = Category.objects.get(id=validate_data['category_id'])
            except Category.DoesNotExist:
                raise serializers.ValidationError("Category nahi mila")
        instance.save()
        return instance
    
class CommentSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    post = serializers.IntegerField(write_only=True)
    content = serializers.CharField()
    author = UserSerializer(read_only=True)
    created_at = serializers.DateTimeField(read_only=True)

    def create(self, validate_data):
        post_id = validate_data.pop('post')

        try:
            post = Post.objects.get(id=post_id)
        except Post.DoesNotExist:
            raise serializers.ValidationError("Post nhi mila")
        
        comment = Comment.objects.create(
            post = post,
            **validate_data
        )
        return comment

    
            