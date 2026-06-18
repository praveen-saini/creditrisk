import random
import os
import markdown

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.conf import settings
from django.contrib.auth.models import User
from src.creditrisk.models.lr.predictors import (
    predict_interest_rate,
    get_states,
    get_credit_agencies,
    get_loan_purposes
)
from src.creditrisk.models.rf.rf_predictors import (predict_interest_rate_rf,
    get_loan_tenures
)

from src.creditrisk.models.nn.nn_predictors import (
    predict_interest_rate_nn,
    get_states_nn,
    get_credit_agencies_nn,
    get_loan_purposes_nn,
    get_loan_tenures_nn,
    get_is_loan_secured_nn
)

def login_view(request):

    if request.user.is_authenticated:
        return redirect("home")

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

    return render(
        request,
        "dashboard/login.html"
    )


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

        for root, dirs, filenames in os.walk(research_path):

            for filename in filenames:

                if filename.endswith(".md"):

                    filepath = os.path.join(root, filename)
                    rel_path = os.path.relpath(filepath, research_path)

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

                    title = filename.replace(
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
                                preview = preview[:140] + "..."

                            break

                    word_count = len(content.split())

                    read_time = max(
                        1,
                        round(word_count / 200)
                    )

                    files.append({
                        "name": rel_path,
                        "title": title,
                        "preview": preview,
                        "read_time": f"{read_time} min read"
                    })

        files.sort(key=lambda x: x["title"])

    return render(
        request,
        "dashboard/blog.html",
        {
            "files": files,
            "count": len(files)
        }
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
                            preview = preview[:140] + "..."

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
        {
            "files": files,
            "count": len(files)
        }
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


def register_view(request):

    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":

        username = request.POST["username"]
        password = request.POST["password"]
        confirm_password = request.POST["confirm_password"]

        if password != confirm_password:

            return render(
                request,
                "dashboard/register.html",
                {
                    "error":
                    "Passwords do not match"
                }
            )

        if User.objects.filter(
            username=username
        ).exists():

            return render(
                request,
                "dashboard/register.html",
                {
                    "error":
                    "Username already exists"
                }
            )

        User.objects.create_user(
            username=username,
            password=password
        )

        return redirect("login")

    return render(
        request,
        "dashboard/register.html"
    )


@login_required
def interest_predictor_view(request):

    prediction = None

    model_type = request.GET.get(
        "model_type",
        "linear"
    )

    if model_type == "linear":

        states = get_states()
        credit_agencies = get_credit_agencies()
        loan_purposes = get_loan_purposes()
        loan_tenures = []

    else:

        states = get_states_nn()
        credit_agencies = get_credit_agencies_nn()
        loan_purposes = get_loan_purposes_nn()
        loan_tenures = get_loan_tenures_nn()

    if request.method == "POST":

        model_type = request.POST["model_type"]

        state = request.POST["state"]
        credit_agency = request.POST["credit_agency"]
        loan_purpose = request.POST["loan_purpose"]

        if model_type == "linear":

            prediction = predict_interest_rate(
                state,
                credit_agency,
                loan_purpose
            )

        elif model_type == "random_forest":

            loan_tenure = request.POST[
                "loan_tenure"
            ]

            original_loan_amount = float(
                request.POST[
                    "original_loan_amount"
                ]
            )

            is_loan_secured = request.POST[
                "is_loan_secured"
            ]

            prediction = predict_interest_rate_rf(
                state,
                credit_agency,
                loan_purpose,
                loan_tenure,
                original_loan_amount,
                is_loan_secured
            )

        elif model_type == "neural_network":

            loan_tenure = request.POST[
                "loan_tenure"
            ]

            original_loan_amount = float(
                request.POST[
                    "original_loan_amount"
                ]
            )

            is_loan_secured = request.POST[
                "is_loan_secured"
            ]

            prediction = predict_interest_rate_nn(
                state,
                credit_agency,
                loan_purpose,
                loan_tenure,
                original_loan_amount,
                is_loan_secured
            )

    return render(
        request,
        "dashboard/interest_predictor.html",
        {
            "prediction": prediction,
            "states": states,
            "credit_agencies": credit_agencies,
            "loan_purposes": loan_purposes,
            "loan_tenures": loan_tenures,
            "model_type": model_type,
        }
    )