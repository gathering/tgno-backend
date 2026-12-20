from rest_framework.fields import Field

from aktuelt.serializers import NewsBodySerializer


class FaqChildPageSerializer(Field):
    def to_representation(self, pages):
        return [
            {
                "id": entry.id,
                "title": entry.title,
                "url": entry.url,
                "body": NewsBodySerializer().to_representation(entry.body),
            }
            for entry in pages.all()
        ]


# A plain Field: wagtail.api.v2.serializers loads the Page model on import (Wagtail 8), which is too early for models.py
class InfoChildPageSerializer(Field):
    def to_representation(self, pages):
        return [
            {
                "id": entry.id,
                "title": entry.title,
                "url": entry.url,
                "intro": entry.body,
                "show_in_menus": entry.show_in_menus,
            }
            for entry in pages.all()
        ]
