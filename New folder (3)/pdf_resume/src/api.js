const BASE_URL = "http://127.0.0.1:8000/api";

export async function sendChat(message) {
  const res = await fetch(`${BASE_URL}/chat/`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ message }),
  });
  return res.json();
}

export async function uploadResume(file, resumeText) {
  const formData = new FormData();
  if (file) formData.append("file", file);
  if (resumeText) formData.append("resume_text", resumeText);

  const res = await fetch(`${BASE_URL}/upload-resume/`, {
    method: "POST",
    body: formData,
  });
  return res.json();
}

export async function tailorResume(jobDescription, resumeText, format) {
  const res = await fetch(`${BASE_URL}/tailor-resume/`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      job_description: jobDescription,
      resume_text: resumeText,
      output_format: format,
    }),
  });
  return res.json();
}
