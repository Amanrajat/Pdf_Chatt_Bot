from django.urls import path
from .views import ChatView, ResumeUploadView, TailorResumeView

urlpatterns = [
    path("chat/", ChatView.as_view()),
    path("upload-resume/", ResumeUploadView.as_view()),
    path("tailor-resume/", TailorResumeView.as_view()),
]
