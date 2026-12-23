G = 9.81


def net_acceleration(T, m):
    """Net vertical acceleration in meters per second squared (taking up as positive)"""
    a = T/m - G
    return a


def ignition_height(v0, a):
    """Height at which the rocket ignites in meters"""
    h = (v0**2)/(2*a)
    return h
