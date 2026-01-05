from rest_framework import serializers


class ChatSerializer(serializers.Serializer):
    message = serializers.CharField()


class ResumeUploadSerializer(serializers.Serializer):
    file = serializers.FileField(required=False)
    resume_text = serializers.CharField(required=False)


class TailorResumeSerializer(serializers.Serializer):
    job_description = serializers.CharField()
    resume_text = serializers.CharField()
    output_format = serializers.ChoiceField(
        choices=["pdf", "docx", "txt"], default="pdf"
    )
