from django.apps import AppConfig


class QuestionsAppConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'questions_app'

    def ready(self):
        import questions_app.signals
