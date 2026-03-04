# Standard Library
from datetime import datetime

# Third Party
# Importiere AFAT Modelle
from afat.models import FatLink

# Django
from django.contrib.auth.decorators import login_required, permission_required
from django.db.models import Count
from django.shortcuts import render
from django.utils import timezone


@login_required
@permission_required("aa_fc_tools.basic_access")
def dashboard(request):
    # --- 1. Zeitraum Auswahl ---
    today = timezone.now().date()
    month_str = request.GET.get("month")

    if month_str:
        try:
            query_date = datetime.strptime(month_str, "%Y-%m").date()
        except ValueError:
            query_date = today
    else:
        query_date = today

    # Filter für den gewählten Monat
    queryset = FatLink.objects.filter(
        created__year=query_date.year, created__month=query_date.month
    )

    # --- 2. Statistik: Welcher FC hat wie viele Flotten gemacht ---
    fc_stats = (
        queryset.values("character__character_name")
        .annotate(fleet_count=Count("id"))
        .order_by("-fleet_count")
    )

    # --- 3. Statistik: Welcher FC fliegt welche Doktrin ---
    fc_doctrine_stats = (
        queryset.values("character__character_name", "fleet")
        .annotate(count=Count("id"))
        .order_by("character__character_name", "-count")
    )

    # --- 4. Statistik: Doktrin Nutzung & Durchschnittliche Piloten ---
    fleets_with_members = queryset.annotate(member_count=Count("fatlinkmember"))

    doctrine_data = {}
    for f in fleets_with_members:
        name = f.fleet
        if name not in doctrine_data:
            doctrine_data[name] = {"count": 0, "total_pilots": 0}

        doctrine_data[name]["count"] += 1
        doctrine_data[name]["total_pilots"] += f.member_count

    doctrine_stats = []
    for name, data in doctrine_data.items():
        avg = data["total_pilots"] / data["count"] if data["count"] > 0 else 0
        doctrine_stats.append({"name": name, "count": data["count"], "avg_pilots": avg})

    doctrine_stats.sort(key=lambda x: x["count"], reverse=True)

    context = {
        "selected_date": query_date,
        "fc_stats": fc_stats,
        "fc_doctrine_stats": fc_doctrine_stats,
        "doctrine_stats": doctrine_stats,
    }

    return render(request, "aa_fc_tools/dashboard.html", context)
