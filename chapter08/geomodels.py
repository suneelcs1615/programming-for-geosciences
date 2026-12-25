def temperature(depth_km, T_surface=25.0, gradient=25.0):
    return T_surface + gradient * depth_km


def pressure(depth_m, rho=2700.0, g=9.81):
    return rho * g * depth_m / 1e6
