from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.decorators import api_view,permission_classes
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly,AllowAny
from django.shortcuts import get_list_or_404
from.models import Post,Category,Comment
from.serializers import PostSerializer, CommentSerializer,RegisterSerializer,LoginSerializer,CategorySerializer
from.permissions import IsAuthorOrReadOnly
import random
import string
from django.contrib.auth.models import User


@api_view(['POST'])
@permission_classes([AllowAny]) 
def register(request):
     serializer = RegisterSerializer(data = request.data)

     if serializer.is_valid():
          user  = serializer.save()
          return Response(
               {'id':user.id, 'username':user.username, 'email':user.email},
               status=status.HTTP_201_CREATED
          )
     return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
@api_view(['POST'])
@permission_classes([AllowAny]) 
def login(request):
     serializer = LoginSerializer(data = request.data)

     if serializer.is_valid():
          username = serializer.validated_data['username']
          password = serializer.validated_data['password']

          user = authenticate(username = username, password = password)

          if user is None:
               return Response(
                    {'error':'Username or Password is wrong'},
                    status=status.HTTP_401_UNAUTHORIZED
               )
          refresh = RefreshToken.for_user(user)

          return Response(
               {
                    'access':str(refresh.access_token),
                    'refresh':str(refresh),
                    'user': {
                         'id':user.id,
                         'username':user.username,
                         'email':user.email
                    }
               }
          )
     return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET','POST'])
@permission_classes([IsAuthenticatedOrReadOnly])
def post_list(request):

    if request.method == "GET":
        post = Post.objects.filter(is_published=True)
        serializer = PostSerializer(post, many=True)
        return Response(serializer.data)
    
    elif request.method == "POST":
        serializer = PostSerializer(data = request.data)

        if serializer.is_valid():
            serializer.save(author = request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.error, status=status.HTTP_400_BAD_REQUEST)
    

@api_view(['GET','PUT','DELETE'])
@permission_classes([IsAuthenticatedOrReadOnly,IsAuthorOrReadOnly])
def post_detail(request,pk):
        post =  get_list_or_404(Post, pk=pk)

        if request.method == 'GET':
             serializer = PostSerializer(post)
             return Response(serializer.data)
        
        elif request.method == 'PUT':
             
             if request.user != post.author:
                  return Response(
                       {"detail":"You can only edit your post"},
                       status=status.HTTP_403_FORBIDDEN
                  )
             
             serializer=PostSerializer(post,data=request.data, partial = True)

             if serializer.is_valid():
                  serializer.save()
                  return Response(serializer.data)
             return Response(serializer.error, status=status.HTTP_400_BAD_REQUEST)
        
        elif request.method == 'DELETE':
             if post.author != request.user:
                  return Response(
                       {"detail":"Only delete your post"},
                       status=status.HTTP_403_FORBIDDEN
                  )
             post.delete()
             return Response(
                 {'detail': 'Post delete ho gya'},
                 status=status.HTTP_204_NO_CONTENT
             )

@api_view(['GET','POST'])
@permission_classes([IsAuthenticatedOrReadOnly])
def post_comments(request,pk):
     post  = get_list_or_404(Post, pk=pk)

     if request.method == 'GET':
          comments = post.comments.all()
          serializer = CommentSerializer(comments, many=True)
          return Response(serializer.data)
     
     elif request.method == 'POST':
          serializer = CommentSerializer(data=request.data)

          if serializer.is_valid():
               serializer.save(author=request.user)
               return Response(serializer.data, status=status.HTTP_201_CREATED)
          
          return Response(serializer.error, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET','PUT','DELETE'])
@permission_classes([IsAuthenticatedOrReadOnly,IsAuthorOrReadOnly])
def comment_detail(request,pk):
     
     comment = get_list_or_404(Comment,pk=pk)

     if request.method == 'GET':
          serializer = CommentSerializer(comment)
          return Response(serializer.data)
     
     elif request.method == 'PUT':
          if comment.author!=request.user:
               return Response(
                   {'detail': 'Sirf apna comment update kar sakte ho'},
                   status=status.HTTP_403_FORBIDDEN 
               )
          serializer = CommentSerializer(comment, data = request.data, partial=True)

          if serializer.is_valid():
               serializer.save()
               return Response(serializer.data)
          return Response(serializer.error, status=status.HTTP_400_BAD_REQUEST)
     
     elif request.method == 'DELETE':
          if comment.author!=request.user:
               return Response(
                {'detail': 'Sirf apna comment delete kar sakte ho'},
                status=status.HTTP_403_FORBIDDEN
            )
          comment.delete()
          return Response(
            {'detail': 'Comment delete ho gya'},
            status=status.HTTP_204_NO_CONTENT
        )
          
@api_view(['GET','POST'])
@permission_classes([IsAuthenticatedOrReadOnly])

def category_list(request):
     if request.method == 'GET':
          categories = Category.objects.all()
          serializer = CategorySerializer(categories, many=True)
          return Response(serializer.data)
     elif request.method == 'POST':
          serializer = CategorySerializer(data = request.data)

          if serializer.is_valid():
               name = serializer.validated_data['name']
               slug = serializer.validated_data.get('slug', name.lower().replace('','-'))

               category = Category.objects.create(
                    name = name,
                    slug = slug
               )
               return Response(
                    CategorySerializer(category).data,
                    status=status.HTTP_201_CREATED
               )
          return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
     

     
          


     

     

        
