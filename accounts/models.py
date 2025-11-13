from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta


class UserActivity(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    action = models.CharField(max_length=10, choices=[('login', 'Login'), ('logout', 'Logout')])
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-timestamp']
        verbose_name_plural = 'User Activities'

    def __str__(self):
        return f"{self.user.username} - {self.action} at {self.timestamp}"

    @classmethod
    def get_recent_users(cls, minutes=15):
        cutoff_time = timezone.now() - timedelta(minutes=minutes)
        recent_activities = cls.objects.filter(timestamp__gte=cutoff_time).order_by('-timestamp')
        
        user_status = {}
        for activity in recent_activities:
            if activity.user_id not in user_status:
                user_status[activity.user_id] = {
                    'username': activity.user.username,
                    'action': activity.action,
                    'timestamp': activity.timestamp.isoformat(),
                }
        
        active_users = [
            data for data in user_status.values() 
            if data['action'] == 'login'
        ]
        
        return active_users

