temp = float(input("Aaj ka temperature (C): "))
humidity = float(input("Humidity (%): "))

if temp >= 40:
    status = "High Heat Alert: bahar ka kaam subah ya shaam ko karein."
elif temp >= 32 and humidity >= 60:
    status = "Humid Heat Warning: pani zyada piyen aur shade mein rahein."
elif temp >= 32:
    status = "Warm Day: regular water breaks lein."
else:
    status = "Normal Day."

print(status)

with open("history.txt", "a", encoding="utf-8") as file:
    file.write(f"Temp: {temp}C, Humidity: {humidity}% -> {status}\n")
