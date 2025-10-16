from django.shortcuts import render
from .models import AirportRoute
from .forms import AirportRouteForm
from django.db.models import Count, Avg, Sum
def dashboard(request):
    total_routes = AirportRoute.objects.count()
    longest_route = AirportRoute.objects.order_by('-duration').first()
    shortest_route = AirportRoute.objects.order_by('duration').first()
    avg_duration = AirportRoute.objects.aggregate(Avg('duration'))['duration__avg']
    total_duration = AirportRoute.objects.aggregate(Sum('duration'))['duration__sum']
    avg_distance = AirportRoute.objects.aggregate(Avg('distance'))['distance__avg']
    total_distance = AirportRoute.objects.aggregate(Sum('distance'))['distance__sum']
    longest_distance_route = AirportRoute.objects.order_by('-distance').first()
    position_stats = AirportRoute.objects.values('position').annotate(count=Count('position'))
    common_airport = AirportRoute.objects.values('airport_code').annotate(count=Count('airport_code')).order_by('-count').first()
    context = {
        'total_routes': total_routes,
        'longest_route': longest_route,
        'shortest_route': shortest_route,
        'avg_duration': round(avg_duration, 2) if avg_duration else 0,
        'total_duration': total_duration or 0,
        'avg_distance': round(avg_distance, 2) if avg_distance else 0,
        'total_distance': total_distance or 0,
        'longest_distance_route': longest_distance_route,
        'position_stats': position_stats,
        'common_airport': common_airport['airport_code'] if common_airport else None,
    }
    return render(request, 'dashboard.html', context)

def add_route(request):
    form = AirportRouteForm(request.POST or None)
    if form.is_valid():
        form.save()
        form = AirportRouteForm()
    routes = AirportRoute.objects.all()
    return render(request, 'add_route.html', {'form': form, 'routes': routes})


def find_longest(request):
    route = AirportRoute.objects.order_by('-duration').first()
    return render(request, 'longest_route.html', {'route': route})


def find_nth_node(request):
    result = None
    if request.method == "POST":
        start = request.POST.get('start')
        direction = request.POST.get('direction')
        n = int(request.POST.get('n', 0))

        routes = AirportRoute.objects.filter(airport_code=start, position=direction)

        if not routes.exists():
            messages.error(request, f"No routes found from {start} in {direction} direction.")
        elif n <= 0 or n > len(routes):
            messages.warning(request, f"Invalid value of n. There are only {len(routes)} routes available.")
        else:
            result = routes[n - 1]
            messages.success(request, f"{n}th route found: {result.connected_to}")
    
    return render(request, 'find_node.html', {'result': result})



def shortest_route(request):
    result = None
    if request.method == "POST":
        start = request.POST.get('start')
        end = request.POST.get('end')

        result = AirportRoute.objects.filter(
            airport_code=start,
            connected_to=end
        ).order_by('duration').first()

        if result:
            messages.success(request, f"Shortest route from {start} to {end} is {result.duration} units long.")
        else:
            messages.error(request, f"No route found from {start} to {end}.")

    return render(request, 'shortest_route.html', {'result': result})

from django.shortcuts import redirect, get_object_or_404
from django.contrib import messages
from .models import AirportRoute

def delete_route(request, route_id):
    route = get_object_or_404(AirportRoute, id=route_id)
    route.delete()
    messages.success(request, f"Route {route.airport_code} ➜ {route.connected_to} deleted successfully!")
    return redirect('add_route')
