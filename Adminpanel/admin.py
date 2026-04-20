from django.contrib import admin
from .models import Category,Topic
from django.utils.html import format_html

class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'category')
    search_fields = ('id', 'category')

admin.site.register(Category,CategoryAdmin)


class TopicAdmin(admin.ModelAdmin):
    def image_tag(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="width:100px;height:100px" />'.format(obj.image.url))
        return "-"
    image_tag.short_description = 'Image'
    
    def category_id(self, obj):
        return obj.category.id
    category_id.short_description = 'Category ID'

    list_display = ('id', 'topic_title', 'short_description', 'category_id', 'image_tag')

admin.site.register(Topic, TopicAdmin)