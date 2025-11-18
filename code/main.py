import Adafruit_DHT
import serial
import time
import RPi.GPIO as GPIO
import requests

# ------------------ GPIO ------------------
GREEN_LED = 17
RED_LED   = 27
BUZZER    = 22

GPIO.setmode(GPIO.BCM)
GPIO.setup(GREEN_LED, GPIO.OUT)
GPIO.setup(RED_LED, GPIO.OUT)
GPIO.setup(BUZZER, GPIO.OUT)

GPIO.output(GREEN_LED, GPIO.LOW)
GPIO.output(RED_LED, GPIO.LOW)
GPIO.output(BUZZER, GPIO.LOW)

# ------------------ Thresholds ------------------
TEMP_TH = 20
HUM_TH  = 72
LDR_TH  = 500

# ------------------ DHT Setup ------------------
DHT_SENSOR = Adafruit_DHT.DHT11
DHT_PIN = 4

temperature = 0.0
humidity = 0.0
last_dht_time = 0
DHT_INTERVAL = 1.0   # Read DHT every 1 sec

# ------------------ Arduino LDR Serial ------------------
try:
    ser = serial.Serial('/dev/ttyACM0', 9600, timeout=0.05)
    time.sleep(2)
    print("Arduino connected.")
except:
    print("Arduino not found.")
    ser = None

ldr_value = 0

# ------------------ ThingSpeak Setup ------------------
WRITE_API_KEY = "YOUR_WRITE_API_KEY_HERE"   # <--- Put your KEY
THINGSPEAK_URL = "https://api.thingspeak.com/update"

last_upload = 0
UPLOAD_INTERVAL = 15   # ThingSpeak FREE limit: every 15 seconds

print("ThingSpeak Cloud Logging Started...")

# ------------------ MAIN LOOP ------------------
try:
    while True:
        now = time.time()

        # -------- Fast LDR Read (50ms) --------
        if ser and ser.in_waiting:
            try:
                raw = ser.readline().decode().strip()
                if raw != "":
                    ldr_value = int(raw)
            except:
                pass

        # -------- Non-blocking DHT read --------
        if now - last_dht_time >= DHT_INTERVAL:
            last_dht_time = now

            h, t = Adafruit_DHT.read_retry(DHT_SENSOR, DHT_PIN)
            if h is not None:
                humidity = h
            if t is not None:
                temperature = t

        # -------- LED and Buzzer Alerts --------
        GPIO.output(GREEN_LED, GPIO.HIGH if ldr_value > LDR_TH else GPIO.LOW)
        GPIO.output(RED_LED, GPIO.HIGH if temperature > TEMP_TH else GPIO.LOW)
        GPIO.output(BUZZER, GPIO.HIGH if humidity > HUM_TH else GPIO.LOW)

        print(f"T:{temperature}C | H:{humidity}% | LDR:{ldr_value}")

        # -------- Upload to ThingSpeak every 15 sec --------
        if now - last_upload >= UPLOAD_INTERVAL:
            last_upload = now

            payload = {
                "api_key": WRITE_API_KEY,
                "field1": temperature,
                "field2": humidity,
                "field3": ldr_value
            }

            try:
                response = requests.get(THINGSPEAK_URL, params=payload)
                print("Uploaded → Entry ID:", response.text)
            except Exception as e:
                print("Upload Error:", e)

        time.sleep(0.05)

except KeyboardInterrupt:
    print("Stopped by user.")

finally:
    GPIO.cleanup()
    if ser:
        ser.close()