import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portal.settings')
import django
django.setup()
from portal.models import Lesson
from django.utils import timezone
from datetime import timedelta

today = timezone.localdate()
monday = today - timedelta(days=today.weekday())
for i, title in enumerate(['Python','SQL','Сети','Английский','Разработка приложений']):
    date = monday + timedelta(days=i)
    start = timezone.make_aware(timezone.datetime.combine(date, timezone.datetime.min.time()).replace(hour=10))
    Lesson.objects.get_or_create(title=title, start=start, defaults={'room':str(301+i)})
