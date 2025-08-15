from django.db import models
from django.contrib.auth.models import User

class submitTrail(models.Model):
    DIFFICULTY_CHOICES = [
        ('Beginner', 'Beginner'),
        ('Intermediate', 'Intermediate'),
        ('Advanced', 'Advanced'),
    ]

    TRAIL_TYPE_CHOICES = [
        ('Loop', 'Loop'),
        ('Out & Back', 'Out & Back'),
        ('Point-to-Point', 'Point-to-Point'),
    ]

    CONDITIONS_CHOICES = [
        ('Muddy', 'Muddy'),
        ('Rocky', 'Rocky'),
        ('Icy', 'Icy'),
        ('Snowy', 'Snowy'),
        ('Dry', 'Dry'),
        ('Wet', 'Wet'),
        ('Hilly', 'Hilly'),
        ('Steep', 'Steep'),
    ]

    ACCESSIBILITY_CHOICES = [
        ('Wheelchair Accessible', 'Wheelchair Accessible'),
        ('Child-Friendly', 'Child-Friendly'),
        ('Dog-Friendly', 'Dog-Friendly'),
        ('Permit Required', 'Permit Required'),
    ]

    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    gps_coordinates = models.CharField(max_length=50)
    start_end_point = models.CharField(max_length=100, blank=True)
    distance = models.FloatField(help_text="In kilometers")
    elevation_gain = models.IntegerField(help_text="In meters")
    difficulty_level = models.CharField(max_length=20, choices=DIFFICULTY_CHOICES)
    trail_type = models.CharField(max_length=20, choices=TRAIL_TYPE_CHOICES)
    estimated_time = models.FloatField(help_text="In hours")
    trail_conditions = models.CharField(max_length=200) 
    accessibility = models.CharField(max_length=200) 
    photo_links = models.TextField(blank=True)
    user_notes = models.TextField(blank=True)
    submitted_by = models.ForeignKey(User, on_delete=models.CASCADE)

    APPROVAL_STATUS = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    ]
    approval_status = models.CharField(max_length=10, choices=APPROVAL_STATUS, default='Pending')
    admin_comments = models.TextField(blank=True)
    date_submitted = models.DateTimeField(auto_now_add=True)
    reviewed_by = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL, related_name='trail_reviews')

    def __str__(self):
        return self.name


class TrailReview(models.Model):
    trail = models.ForeignKey(submitTrail, on_delete=models.CASCADE)
    reviewer = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField(choices=[(i, i) for i in range(1, 6)])
    comment = models.TextField()
    date_posted = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.trail.name} - {self.rating} stars"



class Comment(models.Model):
    trail_name = models.CharField(max_length = 100)
    comment_text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.trail_name} - {self.comment_text[:30]}"