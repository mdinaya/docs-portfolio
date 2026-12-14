openmeteo_response = {
    "latitude": 37.763283,
    "longitude": -122.41286,
    "generationtime_ms": 0.09000301361083984,
    "utc_offset_seconds": 0,
    "timezone": "GMT",
    "timezone_abbreviation": "GMT",
    "elevation": 18.0,
    "daily_units": {"time": "iso8601", "temperature_2m_mean": "°C"},
    "daily": {
        "time": ["2026-12-14", "2026-12-15", "2026-12-16"],
        "temperature_2m_mean": [11.0, 11.6, 12.8],
    },
}

forecast_data = openmeteo_response["daily"]
print(forecast_data)

forecast_data_14 = forecast_data["temperature_2m_mean"][0]
print(forecast_data_14)

forecast_data_15 = forecast_data["temperature_2m_mean"][1]
print(forecast_data_15)

forecast_data_16 = forecast_data["temperature_2m_mean"][2]
print(forecast_data_16)

print(type(forecast_data))
