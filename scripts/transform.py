def transform_weather_data(input_csv="/tmp/weather_kafka.csv"):
    """Transform and clean raw weather data"""
    df = pd.read_csv(input_csv)
    df["temp_fahrenheit"] = (df["temp"] * 9/5) + 32
    df.to_csv("/tmp/weather_transformed.csv", index=False)
    print("✅ Weather data transformed and saved to /tmp/weather_transformed.csv")
    return "/tmp/weather_transformed.csv"
