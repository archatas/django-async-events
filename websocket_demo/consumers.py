import json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from accounts.models import UserActivity


class UserActivityConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_group_name = "user_activity"

        await self.channel_layer.group_add(self.room_group_name, self.channel_name)

        await self.accept()

        active_users = await self.get_active_users()
        await self.send(
            text_data=json.dumps({"type": "initial_data", "users": active_users})
        )

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(self.room_group_name, self.channel_name)

    async def receive(self, text_data):
        pass

    async def user_activity_update(self, event):
        await self.send(
            text_data=json.dumps({"type": "update", "users": event["users"]})
        )

    @database_sync_to_async
    def get_active_users(self):
        return UserActivity.get_recent_users()
