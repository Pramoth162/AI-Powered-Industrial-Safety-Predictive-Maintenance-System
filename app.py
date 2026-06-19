from datetime import datetime
import sqlite3
from flask import *
from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)
app = Flask(__name__)
app.secret_key = "industrial5_secret_key"

@app.route("/", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        conn = sqlite3.connect(
            "database/security.db"
        )

        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT password,
                   role,
                   failed_attempts,
                   locked
            FROM users
            WHERE username=?
            """,
            (username,)
        )

        user = cursor.fetchone()

        if user:

            db_password = user[0]
            role = user[1]
            failed_attempts = user[2]
            locked = user[3]

            # Account already locked

            if locked == 1:

                conn.close()

                return """
                <h2>🔒 Account Locked</h2>
                <p>
                Too many failed login attempts.
                Contact Administrator.
                </p>
                """

            # Correct password

            if check_password_hash(
                db_password,
                password
            ):

                if role == "PENDING":

                    conn.close()

                    return """
                    <h2>⏳ Account Pending Approval</h2>
                    <p>Contact Administrator.</p>
                    """

                # Reset failed attempts

                cursor.execute(
                    """
                    UPDATE users
                    SET failed_attempts=0
                    WHERE username=?
                    """,
                    (username,)
                )

                conn.commit()
                conn.close()

                session["user"] = username
                session["role"] = role

                return redirect(
                    "/dashboard"
                )

            # Wrong password

            else:

                failed_attempts += 1

                if failed_attempts >= 5:

                    cursor.execute(
                        """
                        UPDATE users
                        SET failed_attempts=?,
                            locked=1
                        WHERE username=?
                        """,
                        (
                            failed_attempts,
                            username
                        )
                    )

                    # Log brute force attack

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
        "Brute Force Attack",
        "HIGH",
        datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )
    )
)

                    conn.commit()
                    conn.close()

                    return """
                    <h2>🔒 Account Locked</h2>
                    <p>
                    Too many failed login attempts.
                    Contact Administrator.
                    </p>
                    """

                else:

                    cursor.execute(
                        """
                        UPDATE users
                        SET failed_attempts=?
                        WHERE username=?
                        """,
                        (
                            failed_attempts,
                            username
                        )
                    )

                    conn.commit()
                    conn.close()

                    remaining = 5 - failed_attempts

                    return f"""
                    <h2>❌ Invalid Password</h2>
                    <p>
                    Remaining Attempts:
                    {remaining}
                    </p>
                    <a href="/">Try Again</a>
                    """

        conn.close()

        return """
        <h2>❌ User Not Found</h2>
        <a href="/">Try Again</a>
        """

    return render_template(
        "login.html"
    )
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        hashed_password = generate_password_hash(password)

        conn = sqlite3.connect("database/security.db")
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT id
            FROM users
            WHERE username=?
            """,
            (username,)
        )

        existing_user = cursor.fetchone()

        if existing_user:
            conn.close()

            return """
            <h2>Username Already Exists</h2>
            <a href="/register">Back</a>
            """

        cursor.execute(
            """
            INSERT INTO users (
                username,
                password,
                role
            )
            VALUES (?, ?, ?)
            """,
            (
                username,
                hashed_password,
                "PENDING"
            )
        )

        conn.commit()
        conn.close()

        return redirect("/")

    return render_template("register.html")  

@app.route("/unlock_user/<int:user_id>")
def unlock_user(user_id):

    if session.get("role") != "ADMIN":
        return redirect("/dashboard")

    conn = sqlite3.connect(
        "database/security.db"
    )

    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE users
        SET failed_attempts=0,
            locked=0
        WHERE id=?
        """,
        (user_id,)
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
            f"User ID {user_id} unlocked by Admin",
            "MEDIUM",
            datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )
        )
    )

    conn.commit()
    conn.close()

    return redirect("/users")

@app.route("/approve_users")
def approve_users():

    if session.get("role") != "ADMIN":
        return redirect("/dashboard")

    conn = sqlite3.connect(
        "database/security.db"
    )

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id,
               username
        FROM users
        WHERE role='PENDING'
        """
    )

    pending_users = cursor.fetchall()

    conn.close()

    return render_template(
        "approve_users.html",
        pending_users=pending_users
    )
    
@app.route(
    "/approve/<int:user_id>/<role>"
)
def approve_pending_user(
    user_id,
    role
):

    if session.get("role") != "ADMIN":
        return redirect("/dashboard")

    conn = sqlite3.connect(
        "database/security.db"
    )

    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE users
        SET role=?
        WHERE id=?
        """,
        (
            role,
            user_id
        )
    )

    conn.commit()
    conn.close()

    return redirect(
        "/approve_users"
    )   
    
@app.route(
    "/approve/<int:user_id>/<role>"
)
def approve_user(
    user_id,
    role
):

    if session.get("role") != "ADMIN":
        return redirect("/dashboard")

    conn = sqlite3.connect(
        "database/security.db"
    )

    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE users
        SET role=?
        WHERE id=?
        """,
        (
            role,
            user_id
        )
    )

    conn.commit()
    conn.close()

    return redirect(
        "/approve_users"
    )         

@app.route("/dashboard")
def dashboard():

    if "user" not in session:
        return redirect("/")
    conn = sqlite3.connect(
        "database/security.db"
    )

    cursor = conn.cursor()
    # Total Alerts

    cursor.execute(
        "SELECT COUNT(*) FROM logs"
    )

    total_alerts = cursor.fetchone()[0]

    # Total Users

    cursor.execute(
        "SELECT COUNT(*) FROM users"
    )

    total_users = cursor.fetchone()[0]

    # Latest Sensor Data

    cursor.execute("""
    SELECT
    temperature,
    humidity,
    gas,
    flame,
    ai_status,
    confidence,
    dust,
    factory_status,
    reason
    FROM sensor_data
    ORDER BY id DESC
    LIMIT 1
""")

    sensor = cursor.fetchone()
    print("USER =", session.get("user"))
    print("ROLE =", session.get("role"))
    print("DASHBOARD SENSOR =", sensor)

    # Latest Alert

    cursor.execute("""
        SELECT event
        FROM logs
        ORDER BY id DESC
        LIMIT 1
    """)

    latest_alert = cursor.fetchone()
    
    cursor.execute(
    "SELECT COUNT(*) FROM anomalies"
   )

    total_anomalies = cursor.fetchone()[0]

    conn.close()

    risk_score = 0

    if sensor:

     gas = sensor[2]
     flame = sensor[3]
     ai_status = sensor[4]

    if gas > 400:
        risk_score += 30

    if str(flame) == "1":
        risk_score += 40

    if ai_status == "DANGER":
        risk_score += 30

    elif ai_status == "CAUTION":
        risk_score += 15

    if total_alerts > 5:
        risk_score += 20

    if latest_alert:
        latest_alert = latest_alert[0]
    else:
        latest_alert = "No Alerts"

    print("total_alerts =", total_alerts)
    print("total_users =", total_users)
    print("sensor =", sensor)
    print("total_anomalies =", total_anomalies)
    print("latest_alert =", latest_alert)
    try:

       with open(
        "esp32_status.txt",
        "r"
    ) as f:

        esp32_status = f.read()

    except:

       esp32_status = "OFFLINE"
    return render_template(
        "dashboard.html",
        total_alerts=total_alerts,
        total_users=total_users,
        sensor=sensor,
        risk_score=risk_score,
        total_anomalies=total_anomalies,
        latest_alert=latest_alert,
        esp32_status=esp32_status
    )

@app.route("/logs")
def logs():
    
    if "user" not in session:
     return redirect("/")
    if session.get("role") not in [
    "ADMIN",
    "ANALYST"
]:
     return redirect("/dashboard")

    conn = sqlite3.connect(
        "database/security.db"
    )

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM logs"
    )

    logs = cursor.fetchall()

    conn.close()

    return render_template(
        "logs.html",
        logs=logs
    )

@app.route("/mqtt")
def mqtt():
   if "user" not in session:
    return redirect("/")
   if session.get("role") not in [
    "ADMIN",
    "ANALYST",
    "OPERATOR"
]:
    return redirect("/dashboard")

   conn = sqlite3.connect(
        "database/security.db"
    )

   cursor = conn.cursor()

   cursor.execute("""
SELECT
temperature,
humidity,
gas,
flame,
ai_status,
confidence,
dust,
factory_status,
reason
FROM sensor_data
ORDER BY id DESC
LIMIT 1
""")

   sensor = cursor.fetchone()
   print(sensor)

   conn.close()

   return render_template(
        "mqtt_monitor.html",
        sensor=sensor
    )

@app.route("/ids")
def ids():
    print("CURRENT ROLE =", session.get("role"))
    if "user" not in session:
     return redirect("/")
    if session.get("role") not in [
        "ADMIN",
        "ANALYST"
    ]:
        return redirect("/dashboard") 
 
    conn = sqlite3.connect(
        "database/security.db"
    )

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM logs
        ORDER BY id DESC
        """
    )

    logs = cursor.fetchall()

    conn.close()

    return render_template(
        "ids.html",
        logs=logs
    )

@app.route("/anomalies")
def anomalies():

    if "user" not in session:
        return redirect("/")

    if session.get("role") not in [
        "ADMIN",
        "ANALYST"
    ]:
        return redirect("/dashboard")

    conn = sqlite3.connect(
        "database/security.db"
    )

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM anomalies
        ORDER BY id DESC
        """
    )

    anomalies_list = cursor.fetchall()

    conn.close()

    return render_template(
        "anomalies.html",
        anomalies=anomalies_list
    ) 
    
@app.route("/users")
def users():

    if "user" not in session:
        return redirect("/users")

    if session["role"] != "ADMIN":
        return "❌ Access Denied"

    conn = sqlite3.connect(
        "database/security.db"
    )

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
        id,
        username,
        password,
        role,
        failed_attempts,
        locked
        FROM users
        """
    )

    users = cursor.fetchall()

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM users
        WHERE role='ADMIN'
        """
    )

    admin_count = cursor.fetchone()[0]

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM users
        WHERE locked=1
        """
    )

    locked_count = cursor.fetchone()[0]

    conn.close()

    return render_template(
        "users.html",
        users=users,
        admin_count=admin_count,
        locked_count=locked_count
    )
    
@app.route("/analytics")
def analytics():

    if "user" not in session:
        return redirect("/")
    if session.get("role") not in [
    "ADMIN",
    "ANALYST"
]:
     return redirect("/dashboard")

    conn = sqlite3.connect(
        "database/security.db"
    )

    cursor = conn.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM logs"
    )
    total_alerts = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM users"
    )
    total_users = cursor.fetchone()[0]

    cursor.execute("""
        SELECT temperature,
               humidity,
               gas,
               flame
        FROM sensor_data
        ORDER BY id DESC
        LIMIT 1
    """)

    sensor = cursor.fetchone()

    conn.close()

    risk_score = 0

    if sensor:

        if sensor[2] > 400:
            risk_score += 30

        if sensor[3] == "ON":
            risk_score += 40

    if total_alerts > 5:
        risk_score += 20

    return render_template(
        "analytics.html",
        total_alerts=total_alerts,
        total_users=total_users,
        risk_score=risk_score
    )
    
@app.route("/simulate_attack", methods=["GET", "POST"])
def simulate_attack():

    if "user" not in session:
        return redirect("/")

    conn = sqlite3.connect(
        "database/security.db"
    )

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO logs(
            event,
            severity
            timestamp
        )
        VALUES (?, ?, ?)
        """,
        (
            "Brute Force Attack",
            "HIGH",
            datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )
        )
    )

    conn.commit()
    conn.close()

    return redirect("/logs")    
   
@app.route("/simulate_gas", methods=["GET", "POST"])
def simulate_gas():
   if "user" not in session:
    return redirect("/")

   conn = sqlite3.connect(
        "database/security.db"
    )

   cursor = conn.cursor()

   cursor.execute(
        """
        INSERT INTO logs(
        event,
        severity,
        timestamp
        )

        VALUES(?, ?, ?)
        """,

        (
            "Gas Leak",
            "CRITICAL",
            datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )
        )
    )
   conn.commit()
   conn.close()

   return redirect("/logs")

@app.route("/simulate_anomaly", methods=["GET", "POST"] )
def simulate_anomaly():
   if "user" not in session:
    return redirect("/")

   conn = sqlite3.connect(
        "database/security.db"
    )

   cursor = conn.cursor()

   cursor.execute(
        """
        INSERT INTO logs(
        event,
        severity,
        timestamp
        )

        VALUES(?, ?, ?)
        """,

        (
            "AI Anomaly",
            "HIGH",
            datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )
        )
    )

   conn.commit()
   conn.close()

   return redirect("/logs") 

@app.route("/simulation")
def simulation():

    if "user" not in session:
        return redirect("/")

    if session.get("role") != "ADMIN":
     return redirect("/dashboard")

    return render_template(
        "simulation.html"
    )
     
@app.route("/logout")
def logout():

    session.pop("user", None)

    return redirect("/")     
                
if __name__ == "__main__":

    app.run(debug=True)