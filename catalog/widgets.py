from django.forms import ClearableFileInput
from django.utils.html import format_html


class ImagePreviewInput(ClearableFileInput):
    def render(self, name, value, attrs=None, renderer=None):
        field = super().render(name, value, attrs, renderer)
        if value and hasattr(value, "url"):
            preview = format_html(
                '<a href="{}" target="_blank" rel="noopener"><img src="{}" alt="Joriy rasm" class="image-preview"></a>',
                value.url, value.url,
            )
        else:
            preview = format_html('<span class="image-empty">{}</span>', "Rasm tanlang")
        return format_html(
            '<div class="image-editor"><div class="image-frame">{}</div><div class="image-control">{}</div></div>',
            preview, field,
        )
