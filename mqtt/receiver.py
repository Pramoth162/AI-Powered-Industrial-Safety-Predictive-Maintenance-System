import json
import sqlite3
import paho.mqtt.client as mqtt
from datetime import datetime

BROKER_IP = "10.18.90.4"
TOPIC = "factory/prediction"


def on_message(client, userdata, msg):

    try:

        data = json.loads(
            msg.payload.decode()
        )

        temp = data.get("temp", 0)
        humidity = data.get("humidity", 0)
        gas = data.get("gas", 0)
        dust = data.get("dust", 0)
        flame = data.get("flame", 0)

        env_status = data.get(
            "env_status",
            "UNKNOWN"
        )

        factory_status = data.get(
            "factory_status",
            "UNKNOWN"
        )

        reason = data.get(
            "reason",
            "UNKNOWN"
        )

        confidence = data.get(
            "confidence",
            0
        )

        print("\n======================")
        print("AI DATA RECEIVED")
        print("======================")
        print("Temperature :", temp)
        print("Humidity    :", humidity)
        print("Gas         :", gas)
        print("Dust        :", dust)
        print("Flame       :", flame)
        print("Status      :", env_status)
        print("Factory     :", factory_status)
        print("Reason      :", reason)
        print("Confidence  :", confidence)

        conn = sqlite3.connect(
            "../database/security.db"
        )

        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO sensor_data(
                temperature,
                humidity,
                gas,
                flame,
                ai_status,
                confidence,
                dust,
                factory_status,
                reason
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                temp,
                humidity,
                gas,
                str(flame),
                env_status,
                confidence,
                dust,
                factory_status,
                reason
            )
        )

        # DANGER EVENTS
        if env_status == "DANGER":

            cursor.execute(
                """
                INSERT INTO logs(
                    event,
                    severity,
                    timestamp
                )
                VALUES (?, ?, ?)
                """,
                (
                    reason,
                    "CRITICAL",
                    datetime.now().strftime(
                        "%Y-%m-%d %H:%M:%S"
                    )
                )
            )

            cursor.execute(
                """
                INSERT INTO anomalies(
                    event
                )
                VALUES (?)
                """,
                (
                    reason,
                )
            )

        # CAUTION EVENTS
        elif env_status == "CAUTION":

            cursor.execute(
                """
                INSERT INTO logs(
                    event,
                    severity,
                    timestamp
                )
                VALUES (?, ?, ?)
                """,
                (
                    "HIGH_GAS",
                    "HIGH",
                    datetime.now().strftime(
                        "%Y-%m-%d %H:%M:%S"
                    )
                )
            )

            cursor.execute(
                """
                INSERT INTO logs(
                    event,
                    severity,
                    timestamp
                )
                VALUES (?, ?, ?)
                """,
                (
                    "HIGH_DUST",
                    "HIGH",
                    datetime.now().strftime(
                        "%Y-%m-%d %H:%M:%S"
                    )
                )
            )

            cursor.execute(
                """
                INSERT INTO anomalies(
                    event
                )
                VALUES (?)
                """,
                (
                    reason,
                )
            )

        # Update Last MQTT Receive Time
        with open(
            "../last_data_time.txt",
            "w"
        ) as f:

            f.write(
                datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                )
            )

        conn.commit()
        conn.close()

        print(
            "Data Saved Successfully"
        )

    except Exception as e:

        print(
            "ERROR:",
            e
        )


client = mqtt.Client()

client.on_message = on_message

client.connect(
    BROKER_IP,
    1883,
    60
)

client.subscribe(
    TOPIC
)

print("================================")
print("CONNECTED TO AI MQTT BROKER")
print("BROKER :", BROKER_IP)
print("TOPIC  :", TOPIC)
print("================================")

client.loop_forever()