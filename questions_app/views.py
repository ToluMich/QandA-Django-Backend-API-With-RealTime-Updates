from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Question
import json

@csrf_exempt
def handle_questions(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        question = Question.objects.create(
            text=data.get('text'),
            author=data.get('author', 'Anonymous')
        )
        return JsonResponse({'status': 'created', 'id': question.id})
    return JsonResponse({'error': 'Invalid method'}, status=400)

@csrf_exempt
def flush_database(request):
    if request.method == 'DELETE' or (request.method == 'POST' and request.POST.get('_method') == 'DELETE'):
        count = Question.objects.all().delete()
        return JsonResponse({'status': 'success', 'deleted': count[0]})
    return JsonResponse({'error': 'Unauthorized'}, status=403)