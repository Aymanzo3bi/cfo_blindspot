import os
import uuid
import pandas as pd
from django.conf import settings
from django.shortcuts import render, redirect
from django.http import FileResponse

from .engine import run_full_diagnostic
from .decision_profile_engine import build_decision_profile
from .ai_explainer import generate_profile_explanation, convert_to_board_safe
from .pdf_report import generate_cfo_report

LAST_CONTEXT = None


def upload_view(request):
    if request.method == "POST":
        uploaded_file = request.FILES.get("file")
        if not uploaded_file:
            return render(request, "diagnostic/upload.html", {
                "error": "Please upload an Excel file"
            })

        # Create temp uploads folder
        upload_dir = os.path.join(settings.BASE_DIR, "tmp_uploads")
        os.makedirs(upload_dir, exist_ok=True)

        # Save file to disk
        file_id = f"{uuid.uuid4()}.xlsx"
        file_path = os.path.join(upload_dir, file_id)

        with open(file_path, "wb+") as destination:
            for chunk in uploaded_file.chunks():
                destination.write(chunk)

        # Read columns
        df = pd.read_excel(file_path)

        # Store SAFE data in session
        request.session["file_path"] = file_path
        request.session["columns"] = list(df.columns)

        return redirect("/mapping/")

    return render(request, "diagnostic/upload.html")


def mapping_view(request):
    columns = request.session.get("columns")
    file_path = request.session.get("file_path")

    if not columns or not file_path:
        return redirect("/")

    if request.method == "POST":
        request.session["mapping"] = {
            "revenue": request.POST["revenue"],
            "cash": request.POST["cash"],
            "delay": request.POST["delay"],
        }
        return redirect("/results/")

    return render(request, "diagnostic/mapping.html", {
        "columns": columns
    })


def results_view(request):
    file_path = request.session.get("file_path")
    mapping = request.session.get("mapping")

    if not file_path or not mapping:
        return redirect("/")

    df = pd.read_excel(file_path)
    diagnostics = run_full_diagnostic(df, mapping)

    request.session["diagnostics"] = diagnostics
    return render(request, "diagnostic/results.html", diagnostics)


def questions_view(request):
    if request.method == "POST":
        request.session["answers"] = {
            "risk_response": request.POST.get("risk_response"),
            "delay_concern": request.POST.get("delay_concern"),
            "cfo_role": request.POST.get("cfo_role"),
            "team_trust": request.POST.get("team_trust"),
            "career_regret": request.POST.get("career_regret"),
        }
        return redirect("/profile/")

    return render(request, "diagnostic/questions.html")


def profile_view(request):
    global LAST_CONTEXT

    diagnostics = request.session.get("diagnostics")
    answers = request.session.get("answers")

    if not diagnostics or not answers:
        return redirect("/")

    profile = build_decision_profile(diagnostics, answers)
    explanation = generate_profile_explanation(profile, diagnostics)

    board_safe_ai = convert_to_board_safe(profile["private_text"])
    profile["board_safe_text"] = board_safe_ai

    LAST_CONTEXT = {
        "profile": profile,
        "explanation": explanation,
    }

    return render(request, "diagnostic/profile.html", LAST_CONTEXT)


def download_pdf(request):
    if LAST_CONTEXT is None:
        return redirect("/")

    pdf = generate_cfo_report(LAST_CONTEXT)
    return FileResponse(
        pdf,
        as_attachment=True,
        filename="CFO_Decision_Brief.pdf"
    )
