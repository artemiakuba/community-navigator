from geopy.distance import geodesic

def calculate_distance(
        user_lat,
        user_lon,
        resource_lat,
        resource_lon
):
    return geodesic(
        (user_lat, user_lon),
        (resource_lat, resource_lon)
    ).miles