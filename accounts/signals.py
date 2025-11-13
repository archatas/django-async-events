from django.contrib.auth.signals import user_logged_in, user_logged_out
from django.dispatch import receiver
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
from django_eventstream import send_event
from .models import UserActivity


@receiver(user_logged_in)
def handle_user_login(sender, request, user, **kwargs):
    UserActivity.objects.create(user=user, action='login')
    broadcast_to_all_channels()


@receiver(user_logged_out)
def handle_user_logout(sender, request, user, **kwargs):
    if user:
        UserActivity.objects.create(user=user, action='logout')
        broadcast_to_all_channels()


def broadcast_to_all_channels():
    active_users = UserActivity.get_recent_users()
    
    broadcast_websocket(active_users)
    broadcast_sse(active_users)


def broadcast_websocket(active_users):
    channel_layer = get_channel_layer()
    async_to_sync(channel_layer.group_send)(
        'user_activity',
        {
            'type': 'user_activity_update',
            'users': active_users
        }
    )


def broadcast_sse(active_users):
    send_event('user-activity', 'message', {
        'users': active_users
    })

