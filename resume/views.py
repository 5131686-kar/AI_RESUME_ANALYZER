from django.shortcuts import render
from .models import Resume
import pdfplumber


def upload_resume(request):
    message = ""
    ats_score = 0
    found_skills = []

    if request.method == "POST":
        file = request.FILES.get("resume_file")

        if file:
            # Save resume
            Resume.objects.create(
                resume_file=file
            )

            text = ""

            try:
                # Read PDF content
                with pdfplumber.open(file) as pdf:
                    for page in pdf.pages:
                        page_text = page.extract_text()

                        if page_text:
                            text += page_text

                # Skills to check
                skills_list = [
                    "python",
                    "django",
                    "sql",
                    "html",
                    "css",
                    "javascript",
                    "java",
                    "machine learning",
                    "data analysis"
                ]

                # Find skills
                for skill in skills_list:
                    if skill.lower() in text.lower():
                        found_skills.append(skill)

                # Calculate ATS score
                ats_score = int(
                    (len(found_skills) / len(skills_list)) * 100
                )

                message = "Resume Uploaded Successfully!"

            except Exception as e:
                message = f"Error: {e}"

    return render(
        request,
        "dashboard.html",
        {
            "message": message,
            "ats_score": ats_score,
            "found_skills": found_skills,
        }
    )