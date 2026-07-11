import random

land_cover_map = {
    "Urban": 3,
    "Forest": 1,
    "Agricultural": 0,
    "Water Body": 4,
    "Desert": 2
}

soil_map = {
    "Clay": 0,
    "Loam": 1,
    "Sandy": 2,
    "Silt": 3,
    "Peat": 4
}


def generate_features(state, rainfall, temperature, humidity):

    if state == "Kerala":
        latitude = 10.8505
        longitude = 76.2711

    elif state == "Karnataka":
        latitude = 15.3173
        longitude = 75.7139

    elif state == "Tamil Nadu":
        latitude = 11.1271
        longitude = 78.6569

    else:
        latitude = 20.5937
        longitude = 78.9629

    river_discharge = rainfall * 15 + random.randint(100, 500)

    water_level = rainfall / 40

    elevation = random.randint(10, 800)

    population_density = random.randint(1000, 9000)

    infrastructure = random.randint(0, 1)

    historical_floods = random.randint(0, 1)

    land_cover = land_cover_map["Agricultural"]

    soil = soil_map["Clay"]

    return {
        "Latitude": latitude,
        "Longitude": longitude,
        "Rainfall (mm)": rainfall,
        "Temperature (°C)": temperature,
        "Humidity (%)": humidity,
        "River Discharge (m³/s)": river_discharge,
        "Water Level (m)": water_level,
        "Elevation (m)": elevation,
        "Land Cover": land_cover,
        "Soil Type": soil,
        "Population Density": population_density,
        "Infrastructure": infrastructure,
        "Historical Floods": historical_floods
    }