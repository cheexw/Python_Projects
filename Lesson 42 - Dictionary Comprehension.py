# Lesson 42 - Dicrionary Comprehension

cities_temperature_in_C = {
    "Mondstadt" : 25,
    "Liyue" : 30,
    "Inazuma" : 23,
    "Sumeru" : 35,
    "Fontaine" : 22,
    "Natlan" : 45,
    "Belobog": 18,
    "Xianzhou" : 28,
    "Penacony" : 20
}

cities_temperature_in_K = {key: value + 273 for key, value in cities_temperature_in_C.items()}
print(cities_temperature_in_K)

cities_temperature_in_F = {key: (value * (9/5) + 32) for key, value in cities_temperature_in_C.items()}
print(cities_temperature_in_F)


#Example 2
weather = {
    "Kuala Lumpur" : "sunny",
    "Petaling Jaya" : " rain",
    "Damansara" : "sunny",
    "Subang Jaya / USJ" : "cloudy",
    "Puchong" : "sunny",
    "Seri Kembangan" : "sunny",
    "Ampang" : "cloudy",
    "Sungai Buloh" : "sunny",
    "Lembah Beringin" : "cloudy",
    "Kuala Kubu Bharu" : "rain"
}

sunny_weather = {key: value for key, value in weather.items() if value == "sunny"}
print(sunny_weather)


#Example 3 - Use back dict in Ex 1
def check_temp(value):
    if value >= 30:
        return "Hot"
    elif value >= 20:
        return "Warm"
    else:
        return "Cold"

cities_description = {key: check_temp(value) for key, value in cities_temperature_in_C.items()}
print(cities_description)
