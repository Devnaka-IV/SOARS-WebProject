from django.shortcuts import render
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import authenticate, login
from django.shortcuts import redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import logout
from django.http import HttpResponse
from django.contrib import messages
from django.contrib.auth.decorators import user_passes_test

# Create your views here.


from .models import submitTrail
from django.http import JsonResponse
from .models import Comment



def trail_search(request):
    trails = submitTrail.objects.all()

    name = request.GET.get('name')
    location = request.GET.get('location')
    difficulty = request.GET.get('difficulty')
    trail_type = request.GET.get('trailType')
    min_dist = request.GET.get('distanceMin')
    max_dist = request.GET.get('distanceMax')

    if name:
        trails = trails.filter(name__icontains=name)
    if location:
        trails = trails.filter(location__icontains=location)
    if difficulty:
        trails = trails.filter(difficulty_level=difficulty)
    if trail_type:
        trails = trails.filter(trail_type=trail_type)
    if min_dist:
        trails = trails.filter(distance__gte=min_dist)
    if max_dist:
        trails = trails.filter(distance__lte=max_dist)

    return render(request, 'core/trail_search.html', {'trails': trails})



def index(request):
    return render(request, 'core/index.html')

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('trail_related_forms')  
    else:
        form = AuthenticationForm()

    return render(request, 'core/login.html', {'form': form})


def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('index')
    else:
        form = UserCreationForm()

    return render(request, 'core/register.html', {'form': form})

def trail_related_forms(request):
    return render(request, 'core/trail_related_forms.html')


def user_profile_form(request):
    return render(request, 'core/UserProfileForm.html')


def submit_trail(request):
    if request.method == "POST":
        
        conditions = ",".join(request.POST.getlist("conditions"))
        accessibility = ",".join(request.POST.getlist("accessibility"))
        
        submit_trail.objects.create(
            trail_name=request.POST.get("trail_name"),
            location=request.POST.get("location"),
            gps_coordinates=request.POST.get("gps_coordinates"),
            start_end_point=request.POST.get("start_end_point"),
            total_distance=request.POST.get("total_distance"),
            elevation_gain=request.POST.get("elevation_gain"),
            difficulty_level=request.POST.get("difficulty_level"),
            trail_type=request.POST.get("trail_type"),
            estimated_time=request.POST.get("estimated_time"),
            conditions=conditions,
            accessibility=accessibility,
            photos=request.POST.get("photos"),
            notes=request.POST.get("notes")
        )
        return redirect("trail_successful")  

    return render(request, 'core/submit_trail.html')

    
from django.shortcuts import render, redirect
from .models import TrailReview

def trail_review(request):
    if request.method == 'POST':
        trail_name = request.POST.get('trail_name')
        rating = request.POST.get('rating')
        feedback = request.POST.get('feedback')

        if trail_name and rating and feedback:
            TrailReview.objects.create(
                trail_name=trail_name,
                rating=int(rating),
                feedback=feedback
            )
            return redirect('index')  

    return render(request, 'core/TrailReview.html')

def logout_view(request):
    logout(request)
    return redirect('index')


def comment_form(request):
    return render(request, 'core/commentform.html')

def submit_comment(request):
    if request.method == 'POST':
        trail_name = request.POST.get('trail_name')
        comment_text = request.POST.get('Comment_text')

        Comment.objects.create(
            trail_name=trail_name,
            comment_text=comment_text
        )
        return redirect('CommentForm')  
    return render(request, 'core/CommentForm.html')


def is_admin(user):
    return user.is_authenticated and user.is_staff



from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User

def Adminlogin(request):
    logout(request)
    
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()
        
        # First try authenticating as staff user
        user = authenticate(request, username=username, password=password)
        
        # Fallback to hardcoded credentials if needed (not recommended for production)
        if user is None and username == "Admin" and password == "thisisadmin":
            try:
                user = User.objects.get(username="Admin")
                if not user.is_active or not user.is_staff:
                    messages.error(request, "Admin account is disabled")
                    return redirect('Adminlogin')
            except User.DoesNotExist:
                messages.error(request, "Admin account not found")
                return redirect('Adminlogin')
        
        if user is not None and user.is_staff:
            login(request, user)
            next_url = request.POST.get('next') or 'AdminRelatedForms'
            return redirect('AdminRelatedForms')
        else:
            messages.error(request, "Invalid admin credentials")
            return redirect('Adminlogin')

    return render(request, 'core/Adminlogin.html', {
        'next': request.GET.get('next', '')
    })

@user_passes_test(is_admin, login_url='Adminlogin')   
def AdminRelatedForms(request):
    return render(request, 'core/AdminRelatedForms.html')

@user_passes_test(is_admin, login_url='Adminlogin')   
def AdminTrailApprovalForms(request):
    if request.method == "POST":
        trail_name = request.POST.get("TrailName","").strip()
        edit_trail_data = request.POST.get("EditTrialData", "").strip()
        approval_status = request.POST.get("AprrovalStatus", "").strip()
        comment = request.POST.get("Comment", "").strip()

        if not trial_name or not edit_trail_data or not approval_status or not comment:
            messages.error(request, "All fields are required.")
            return redirect("AdminTrailApprovalForm")

            messages.success(request, "Trial approval submitted succesfuuly")
            return redirect("AdminTrailApprovalForm")

    return render(request, "core/AdminRelatedForms.html")


def admin_trail_approval_form(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        user_status = request.POST.get('UserStatus')
        reason = request.POST.get('Reason')
        admin_notes = request.POST.get('AdminNotes')

        if not username or not user_status:
            messages.error(request, "Username and User Status are required.")
            return redirect('AdminTrailApprovalForms')

        if user_status in ['Suspended', 'Banned'] and not reason:
            messages.error(request, "Reason is required for Suspended or Banned users.")
            return redirect('AdminTrailApprovalForms')

        print(f"User: {username}, Status: {user_status}, Reason: {reason}, Notes: {admin_notes}")

        messages.success(request, "User status updated successfully.")
        return redirect('AdminTrailApprovalForms')

    return render(request, 'core/UserManagementApprovalForm.html')



@user_passes_test(is_admin, login_url='Adminlogin')
def UserManagementApprovalForm(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        user_status = request.POST.get('UserStatus')
        reason = request.POST.get('Reason', '').strip()
        admin_notes = request.POST.get('AdminNotes', '').strip()

        
        if not username:
            messages.error(request, "Username is required!")
            return redirect('UserManagementApprovalForm')
            
        if not user_status:
            messages.error(request, "Please select a user status!")
            return redirect('UserManagementApprovalForm')
            
        if user_status in ['Suspended', 'Banned'] and not reason:
            messages.error(request, "Reason is required for Suspended/Banned status!")
            return redirect('UserManagementApprovalForm')

        print(f"""
        User Management Update:
        - Username: {username}
        - New Status: {user_status}
        - Reason: {reason}
        - Admin Notes: {admin_notes}
        """)
        
        messages.success(request, f"Status updated for {username} to {user_status}")
        return redirect('UserManagementApprovalForm')

    return render(request, 'core/UserManagementApprovalForm.html')

@user_passes_test(is_admin, login_url='Adminlogin')
def ReportedContentReviewForm(request):
    if request.method == 'POST':
        
        content_type = request.POST.get('content_type', '').strip()
        content_id = request.POST.get('content_id', '').strip()
        reason = request.POST.get('reason', '').strip()
        decision = request.POST.get('decision', '').strip()
        notes = request.POST.get('notes', '').strip()

        
        if not all([content_type, content_id, reason, decision]):
            messages.error(request, "All required fields must be filled!")
            return redirect('ReportedContentReviewForm')

        print("\n=== REPORTED CONTENT REVIEW ===")
        print(f"Type: {content_type}")
        print(f"ID/URL: {content_id}")
        print(f"Reason: {reason}")
        print(f"Decision: {decision}")
        print(f"Notes: {notes}")
        print("=============================\n")

        messages.success(request, f"Content {content_id} marked as {decision}")
        return redirect('ReportedContentReviewForm')

    return render(request, 'core/ReportedContentReviewForm.html')