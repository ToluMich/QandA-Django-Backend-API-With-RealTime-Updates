from django.db.models.signals import post_save
from django.dispatch import receiver
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
from .models import Question

@receiver(post_save, sender=Question)
def broadcast_new_question(sender, instance, created, **kwargs):
    if created:
        channel_layer = get_channel_layer()
        payload = {
            'id': instance.id,
            'text': instance.text,
            'author': instance.author,
            'status': instance.status,
            'created_at': str(instance.created_at)
        }
        async_to_sync(channel_layer.group_send)(
            'live_questions',
            {
                'type': 'send_question_update',
                'payload': payload
            }
        )