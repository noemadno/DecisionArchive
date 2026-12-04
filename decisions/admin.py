from django.contrib import admin

from .models import Decision
from .forms import DecisionAdminForm

from jalali_suite.admin import JalaliDateAdminMixin


admin.site.site_header = "بایگانی تصمیم‌ها"
admin.site.site_title = "بایگانی تصمیم‌ها"
admin.site.index_title = "مدیریت تصمیم‌ها"


@admin.register(Decision)
class DecisionAdmin(JalaliDateAdminMixin, admin.ModelAdmin):
    form = DecisionAdminForm

    jalali_widgets_for_gregorian_fields = True

    list_display = (
        "title",
        "decision_date",
        "status",
        "outcome_date",
        "result_icon",
    )

    list_filter = (
        "status",
        "decision_date",
    )

    search_fields = (
        "title",
        "description",
    )

    ordering = ("-decision_date", "-id")

    list_per_page = 20

    date_hierarchy = "decision_date"

    empty_value_display = "—"

    fieldsets = (
        ("اطلاعات تصمیم", {
            "fields": (
                "title",
                "description",
                "decision_date",
            )
        }),
        ("نتیجه تصمیم", {
            "fields": (
                "status",
                "outcome_date",
                "success_result",
                "failure_reason",
            )
        }),
    )

    @admin.display(description="نتیجه", boolean=True)
    def result_icon(self, obj):
        if obj.status == Decision.Status.COMPLETED:
            return True

        if obj.status == Decision.Status.NOT_COMPLETED:
            return False

        return None