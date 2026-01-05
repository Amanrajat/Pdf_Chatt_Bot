import os
from django.conf import settings
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .serializers import (
    ChatSerializer,
    ResumeUploadSerializer,
    TailorResumeSerializer,
)
from .llm_service import call_llm
from .resume_parser import parse_pdf, parse_docx
from .resume_generator import generate_pdf, generate_docx, generate_txt


class ChatView(APIView):
    def post(self, request):
        serializer = ChatSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        message = serializer.validated_data["message"]
        response = call_llm(message)

        return Response({"response": response})


class ResumeUploadView(APIView):
    def post(self, request):
        serializer = ResumeUploadSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        file = serializer.validated_data.get("file")
        resume_text = serializer.validated_data.get("resume_text")

        if file:
            path = os.path.join(settings.MEDIA_ROOT, "uploads", file.name)
            with open(path, "wb+") as f:
                for chunk in file.chunks():
                    f.write(chunk)

            if file.name.endswith(".pdf"):
                resume_text = parse_pdf(path)
            elif file.name.endswith(".docx"):
                resume_text = parse_docx(path)

        return Response({"resume_text": resume_text})


class TailorResumeView(APIView):
    def post(self, request):
        serializer = TailorResumeSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        jd = serializer.validated_data["job_description"]
        resume = serializer.validated_data["resume_text"]
        output_format = serializer.validated_data["output_format"]

        prompt = f"""
You are an ATS resume expert.

JOB DESCRIPTION:
{jd}

CANDIDATE RESUME:
{resume}

Tailor the resume strictly for this job.
"""

        tailored_text = call_llm(prompt)

        output_dir = os.path.join(settings.MEDIA_ROOT, "outputs")
        os.makedirs(output_dir, exist_ok=True)

        file_name = f"tailored_resume.{output_format}"
        output_path = os.path.join(output_dir, file_name)

        if output_format == "pdf":
            generate_pdf(tailored_text, output_path)
        elif output_format == "docx":
            generate_docx(tailored_text, output_path)
        else:
            generate_txt(tailored_text, output_path)

        return Response({
            "message": "Resume generated successfully",
            "download_url": f"/media/outputs/{file_name}",
        })
