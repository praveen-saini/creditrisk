import random
import os
import markdown

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.conf import settings


def login_view(request):

    if request.method == "POST":

        username = request.POST["username"]
        password = request.POST["password"]

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect("home")

        return render(
            request,
            "dashboard/login.html",
            {"error": "Invalid credentials"}
        )

    return render(request, "dashboard/login.html")


@login_required
def home_view(request):

    result = None

    if request.method == "POST":
        result = random.choice(["H", "T"])

    return render(
        request,
        "dashboard/home.html",
        {"result": result}
    )


@login_required
def blog_view(request):

    research_path = os.path.join(
        settings.BASE_DIR,
        "docs",
        "research"
    )

    files = []

    if os.path.exists(research_path):

        for file in os.listdir(research_path):

            if file.endswith(".md"):

                filepath = os.path.join(
                    research_path,
                    file
                )

                with open(
                    filepath,
                    "r",
                    encoding="utf-8"
                ) as f:

                    content = f.read()

                lines = [
                    line.strip()
                    for line in content.splitlines()
                    if line.strip()
                ]

                title = file.replace(
                    ".md",
                    ""
                ).replace(
                    "-",
                    " "
                ).title()

                preview = "Click to explore this article."

                for line in lines:

                    if not line.startswith("#"):

                        preview = line

                        if len(preview) > 180:
                            preview = preview[:180] + "..."

                        break

                word_count = len(content.split())

                read_time = max(
                    1,
                    round(word_count / 200)
                )

                files.append({
                    "name": file,
                    "title": title,
                    "preview": preview,
                    "read_time": f"{read_time} min read"
                })

    return render(
        request,
        "dashboard/blog.html",
        {"files": files}
    )


@login_required
def blog_detail(request, filename):

    filepath = os.path.join(
        settings.BASE_DIR,
        "docs",
        "research",
        filename
    )

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    html_content = markdown.markdown(content)

    return render(
        request,
        "dashboard/blog_detail.html",
        {
            "content": html_content,
            "filename": filename
        }
    )


@login_required
def datasets_view(request):

    dataset_path = os.path.join(
        settings.BASE_DIR,
        "docs",
        "datasets"
    )

    files = []

    if os.path.exists(dataset_path):

        for file in os.listdir(dataset_path):

            if file.endswith(".md"):

                filepath = os.path.join(
                    dataset_path,
                    file
                )

                with open(
                    filepath,
                    "r",
                    encoding="utf-8"
                ) as f:

                    content = f.read()

                lines = [
                    line.strip()
                    for line in content.splitlines()
                    if line.strip()
                ]

                title = file.replace(
                    ".md",
                    ""
                ).replace(
                    "-",
                    " "
                ).title()

                preview = "Dataset documentation."

                for line in lines:

                    if not line.startswith("#"):

                        preview = line

                        if len(preview) > 180:
                            preview = preview[:180] + "..."

                        break

                word_count = len(content.split())

                files.append({
                    "name": file,
                    "title": title,
                    "preview": preview,
                    "word_count": word_count
                })

    return render(
        request,
        "dashboard/data.html",
        {"files": files}
    )


@login_required
def dataset_detail(request, filename):

    filepath = os.path.join(
        settings.BASE_DIR,
        "docs",
        "datasets",
        filename
    )

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    html_content = markdown.markdown(content)

    return render(
        request,
        "dashboard/data_detail.html",
        {
            "content": html_content,
            "filename": filename
        }
    )


@login_required
def logout_view(request):
    logout(request)
    return redirect('login')