'''Математика по расчету углов'''
from math import asin, tan, cos, atan, sqrt, radians, degrees, acos, atan2
from parameters import knee_sizes

def counts_angles(coordinat):
    """Функция считает углы расположения коленьев"""
    hypotenuseXY = sqrt(float(coordinat['X'])**2 + float(coordinat['Y'])**2)
    hypotenuseXYZ = sqrt(hypotenuseXY**2 + float(coordinat['Z'])**2)
    if hypotenuseXYZ == 0:
        return 0, 0, 0, 0, 0
    time_feed = hypotenuseXYZ/float(coordinat['F']) if float(coordinat['F']) != 0 else 0
    theta = atan2(float(coordinat['Y']), float(coordinat['X']))
    alfa_1 = acos((knee_sizes["second"]**2 + hypotenuseXYZ**2 - knee_sizes["third"]**2)/(2*knee_sizes["second"] * hypotenuseXYZ))
    beta = acos((knee_sizes["second"]**2 + knee_sizes["third"]**2 - hypotenuseXYZ**2)/(2 * knee_sizes["second"] * knee_sizes["third"]))
    gamma_1 = 180 - degrees(alfa_1) - degrees(beta)
    alfa_2 = asin(float(coordinat['Z'])/hypotenuseXYZ)# if hypotenuseXYZ !=0 else alfa_2 = 0
    alfa = degrees(alfa_1) + degrees(alfa_2) + 90
    gamma_2 = acos(float(coordinat['Z'])/hypotenuseXYZ)# if hypotenuseXYZ !=0 else gamma_2 = 0
    gamma = gamma_1 + degrees(gamma_2)

    return round(alfa, 5), round(degrees(beta), 5), round(gamma, 5), round(degrees(theta), 5), round(time_feed, 5)
