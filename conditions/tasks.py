from celery import shared_task
from PIL import Image
from .models import ConditionReport


@shared_task
def resize_condition_photo(report_id):
    try:
        report = ConditionReport.objects.get(pk=report_id)
    except ConditionReport.DoesNotExist:
        return

    if not report.photo:
        return

    img_path = report.photo.path
    with Image.open(img_path) as img:
        if img.width > 1200 or img.height > 1200:
            img.thumbnail((1200, 1200))
            img.save(img_path)