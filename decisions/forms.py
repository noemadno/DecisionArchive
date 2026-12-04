from django import forms

from .models import Decision


class DecisionAdminForm(forms.ModelForm):

    class Meta:
        model = Decision
        fields = "__all__"

    def clean(self):
        cleaned_data = super().clean()

        status = cleaned_data.get("status")
        outcome_date = cleaned_data.get("outcome_date")
        success_result = cleaned_data.get("success_result")
        failure_reason = cleaned_data.get("failure_reason")

        if status == Decision.Status.PENDING:
            if outcome_date:
                self.add_error(
                    "outcome_date",
                    "برای تصمیم در انتظار، تاریخ نتیجه نباید وارد شود"
                )

            if success_result and success_result.strip():
                self.add_error(
                    "success_result",
                    "برای تصمیم در انتظار، نتیجه نباید وارد شود"
                )

            if failure_reason and failure_reason.strip():
                self.add_error(
                    "failure_reason",
                    "برای تصمیم در انتظار، دلیل انجام نشدن نباید وارد شود"
                )

        elif status == Decision.Status.COMPLETED:
            if not outcome_date:
                self.add_error(
                    "outcome_date",
                    "تاریخ انجام تصمیم الزامی است"
                )

            if not success_result or not success_result.strip():
                self.add_error(
                    "success_result",
                    "ثبت نتیجه تصمیم الزامی است"
                )

            if failure_reason and failure_reason.strip():
                self.add_error(
                    "failure_reason",
                    "برای تصمیم انجام شده، دلیل انجام نشدن نباید وارد شود"
                )

        elif status == Decision.Status.NOT_COMPLETED:
            if not outcome_date:
                self.add_error(
                    "outcome_date",
                    "تاریخ مشخص شدن نتیجه الزامی است"
                )

            if success_result and success_result.strip():
                self.add_error(
                    "success_result",
                    "برای تصمیم انجام نشده، نتیجه مثبت نباید وارد شود"
                )

            if not failure_reason or not failure_reason.strip():
                self.add_error(
                    "failure_reason",
                    "دلیل انجام نشدن تصمیم الزامی است"
                )

        return cleaned_data