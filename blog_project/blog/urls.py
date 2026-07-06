from django.urls import path, include
from . import views 



urlpatterns = [
    #POST
    path('post/',views.post_list,name='post_list'),
    path('post/<int:pk>/',views.post_detail,name='post_detail'),
    #COMMENT
    path('post/<int:pk>/comments/',views.post_comments,name='post_comments'),
    path('comment/<int:pk>/',views.comment_detail,name='comment_detail'),
    #CATEGORY
    path('categories/', views.category_list, name='category_list'),
    #AUTH
    path('auth/register/', views.register, name='register'),
    path('auth/login/', views.login , name='login')

]