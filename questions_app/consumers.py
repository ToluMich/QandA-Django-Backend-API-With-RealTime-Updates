import json
from channels.generic.websocket import AsyncWebsocketConsumer

class QuestionConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_group_name = 'live_questions'
        # Join the broadcast group
        await self.channel_layer.group_add(self.room_group_name, self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(self.room_group_name, self.channel_name)

    # Method to push data to the frontend
    async def send_question_update(self, event):
        await self.send(text_data=json.dumps(event['payload']))