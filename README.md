# **Smart Environment Monitoring System – Task 3**


This project implements a **Smart Environment Monitoring System** using a **Raspberry Pi + Arduino Nano** hybrid setup.
It reads **Temperature, Humidity, and Light Intensity**, triggers alerts using LEDs and a buzzer, logs data, and uploads readings to **ThingSpeak Cloud** for visualization.

---

## 📌 **1. Project Overview**

This system continuously monitors:

* **Temperature (DHT11)**
* **Humidity (DHT11)**
* **Light Intensity (LDR via Arduino Nano ADC)**

Actions performed:

* **Green LED ON** → Low light
* **Red LED ON** → High temperature (>20°C)
* **Buzzer ON** → High humidity (>72%)
* **Uploads data to ThingSpeak every 15 seconds**
* **Live serial output + CSV logs**
* **ThingSpeak cloud dashboard graph**

This setup showcases **sensor integration, GPIO control, ADC bridging, data logging, and IoT cloud upload**.

---

## 🧰 **2. Hardware Components Used**

| Component                             | Quantity |
| ------------------------------------- | -------- |
| Raspberry Pi  Model 3B                | 1        |
| Arduino Nano (USB ADC bridge for LDR) | 1        |
| DHT11 Temperature + Humidity Sensor   | 1        |
| LDR                                   | 1        |
| 10kΩ Resistor (for LDR divider)       | 1        |
| Green LED                             | 1        |
| Red LED                               | 1        |
| Active Buzzer                         | 1        |
| Jumper Wires                          | —        |

---

## 🔌 **3. Pin Connections**

### **DHT11 → Raspberry Pi**

| DHT Pin | Raspberry Pi |
| ------- | ------------ |
| VCC     | 5V           |
| GND     | GND          |
| DATA    | GPIO 4       |

---

### **LEDs & Buzzer → Raspberry Pi**

| Component | GPIO Pin | Notes                  |
| --------- | -------- | ---------------------- |
| Green LED | GPIO 17  | 220Ω resistor to GND   |
| Red LED   | GPIO 27  | 220Ω resistor to GND   |
| Buzzer    | GPIO 22  | Active buzzer directly |

---

### **LDR → Arduino Nano (Voltage Divider)**

```
5V → LDR → A4 → 10k → GND
```

---

### **Arduino Nano → Raspberry Pi**

| Nano Port | Raspberry Pi                               |
| --------- | ------------------------------------------ |
| USB       | Acts as ADC serial bridge (`/dev/ttyACM0`) |

### **Circuit Diagram**

![Circuit diagram showing connections between Raspberry Pi, Arduino Nano, DHT11 sensor, LDR, LEDs, and buzzer](images/circuit_diagram.png)

### **Physical Setup**

![Physical setup of the Smart Environment Monitoring System with all components connected](images/setup.jpg)

---

## 🖥️ **4. Software Setup**

### **Install required Python libraries**

```bash
pip install adafruit-circuitpython-dht RPi.GPIO pyserial requests
```

---

## 🧪 **5. How the System Works**

* The **Arduino Nano** reads the **LDR** value through analog pin A4 and streams it over USB.
* Raspberry Pi reads:

  * LDR from `/dev/ttyACM0`
  * Temperature & humidity using `Adafruit_DHT`
* Alerts:

  * If **ldr > 500** → Green LED ON
  * If **temp > 20°C** → Red LED ON
  * If **humidity > 72%** → Buzzer ON
* Data is printed live:

  ```text
  T:23.0C | H:71% | LDR:1005
  ```

* Every **15 seconds** the Pi uploads readings to **ThingSpeak Cloud**.
* A local CSV file logs all readings.

---

## 🌐 **6. ThingSpeak Cloud Dashboard**

ThingSpeak channel fields:

| Field   | Parameter   |
| ------- | ----------- |
| Field 1 | Temperature |
| Field 2 | Humidity    |
| Field 3 | LDR         |

### **Dashboard Screenshot**

![ThingSpeak cloud dashboard displaying real-time graphs of temperature, humidity, and LDR sensor data](images/cloud_dashboard.jpg)

---

## 🗂️ **7. Repository Structure**

```text
TASK 3/
├── code/
│    └── main.py
│
├── images/
│    ├── circuit_diagram.png
│    ├── cloud_dashboard.jpg
│    ├── setup.jpg
│    └── working.gif
│
├── data_logs.csv
└── README.md
```

---

## 📄 **8. CSV Log File**

A sample data log is included in:

```text
data_logs.csv
```

This log was generated during system testing and includes light variation events.

---

## ▶️ **9. Running the Project**

### **Run the monitoring + cloud upload system**

```bash
cd TASK3/code
python3 main.py
```

### **Typical output**

```text
T:23.0C | H:71% | LDR:1005
Uploaded → Entry ID: 4123
```

---

## 🚨 **10. Alerts Demonstration**

* Turning ON room light rapidly reduces LDR → triggers **Green LED**
* Increasing temperature (hand over sensor) → **Red LED ON**
* Blowing over DHT11 raises humidity → **Buzzer ON**

### **Working Demo**

![Animated demonstration showing LEDs and buzzer responding to environmental changes in real-time](images/working.gif)

---

## 🎥 **11. Demo Video**

👉 **[Demo Video Link](https://drive.google.com/file/d/1fDzZvVtS0jYDKQ7f7-xOPgspORvYBdVF/view?usp=drivesdk)**

