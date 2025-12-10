from django.apps import AppConfig


class BloghubConfig(AppConfig):
    name = 'bloghub'

    def ready(self):
        import bloghub.signals

    