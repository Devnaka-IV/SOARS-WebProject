"""
URL configuration for Iteration3 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.urls import path
from core import views
from core.views import submit_trail

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('trail_search/', views.trail_search, name='trail_search'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('trail_related_forms', views.trail_related_forms, name = 'trail_related_forms'),
    path('submit_trail/', submit_trail, name='submit_trail'),
    path('trail_review/', views.trail_review, name='TrailReview'),
    path('logout/', views.logout_view, name='logout'),
    path('comment/', views.submit_comment, name='CommentForm'),
    path('Adminlogin/', views.Adminlogin, name = 'Adminlogin'),
    path('AdminRelatedForms/', views.AdminRelatedForms, name = 'AdminRelatedForms'),
    path('AdminTrailApproval/', views.AdminTrailApprovalForms, name = 'AdminTrailApprovalForms'),
    path('admin/trail-approval/', views.admin_trail_approval_form, name='AdminTrailApprovalForms'),
    path('admin/user-management/', views.UserManagementApprovalForm, name='UserManagementApprovalForm'),
    path('admin/reported-content/', views.ReportedContentReviewForm, name='ReportedContentReviewForm'),
    path('user-profile/', views.user_profile_form, name='UserProfileForm'),
]


