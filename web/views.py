from django.shortcuts import render

from . import content


def home(request):
    return render(
        request,
        "web/home.html",
        {
            "branches": content.BRANCHES,
            "team": content.TEAM,
            "services": content.SERVICES,
        },
    )


def certificates(request):
    return render(request, "web/certificates.html")
