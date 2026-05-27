import math

x = 4
y = 3
z = 2

R = math.sqrt(x*x + y*y + z*z)

azimuth_rad = math.atan2(y, x)
azimuth_deg = math.degrees(azimuth_rad)

horizontal = math.sqrt(x*x + y*y)

elevation_rad = math.atan2(z, horizontal)
elevation_deg = math.degrees(elevation_rad)

print("Range:", R)
print("Azimuth:", azimuth_deg)
print("Elevation:", elevation_deg)