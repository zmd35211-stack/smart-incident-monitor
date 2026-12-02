
from flask import Flask, jsonify, Response, request, render_template_string
from prometheus_client import (
    Counter,
    Histogram,
    Gauge,
    generate_latest,
    CONTENT_TYPE_LATEST
)
import time

app = Flask(__name__)

# Store application health state
app_healthy = True

# Prometheus metrics
REQUEST_COUNT = Counter(
    "app_requests_total",
    "Total number of application requests",
    ["method", "endpoint", "status"]
)

REQUEST_LATENCY = Histogram(
    "app_request_duration_seconds",
    "Time taken to process application requests",
    ["endpoint"]
)

APP_HEALTH = Gauge(
    "app_health_status",
    "Application health: 1 = healthy, 0 = unhealthy"
)

APP_HEALTH.set(1)


# Record request start time
@app.before_request
def before_request():
    app.request_start_time = time.time()


# Record request metrics
@app.after_request
def after_request(response):
    start_time = getattr(app, "request_start_time", None)

    if start_time and request.path != "/metrics":
        duration = time.time() - start_time

        REQUEST_COUNT.labels(
            request.method,
            request.endpoint or "unknown",
            response.status_code
        ).inc()

        REQUEST_LATENCY.labels(
            request.endpoint or "unknown"
        ).observe(duration)

    return response


# Central project dashboard
@app.route("/")
def home():
    return render_template_string("""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Smart Incident Monitor</title>

    <style>
        * {
            box-sizing: border-box;
        }

        body {
            margin: 0;
            font-family: Arial, Helvetica, sans-serif;
            background: #f4f7fb;
            color: #172033;
        }

        header {
            background: #111827;
            color: white;
            padding: 28px 6%;
        }

        header h1 {
            margin: 0 0 10px;
            font-size: 30px;
        }

        header p {
            margin: 0;
            color: #cbd5e1;
        }

        main {
            max-width: 1200px;
            margin: 30px auto;
            padding: 0 20px;
        }

        .status-panel {
            background: white;
            border-radius: 14px;
            padding: 22px;
            margin-bottom: 25px;
            box-shadow: 0 4px 16px rgba(0, 0, 0, 0.05);
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 15px;
        }

        .status-panel h2 {
            margin: 0 0 8px;
            font-size: 20px;
        }

        .status-text {
            font-weight: bold;
            color: #16a34a;
        }

        .section-title {
            margin: 30px 0 15px;
            font-size: 22px;
        }

        .services {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
            gap: 18px;
        }

        .service-card {
            background: white;
            padding: 22px;
            border-radius: 14px;
            box-shadow: 0 4px 16px rgba(0, 0, 0, 0.05);
            border: 1px solid #e5eaf1;
        }

        .service-card h3 {
            margin: 0 0 10px;
        }

        .service-card p {
            color: #64748b;
            line-height: 1.5;
            min-height: 45px;
        }

        a.service-link {
            display: inline-block;
            margin-top: 8px;
            padding: 10px 15px;
            background: #2563eb;
            color: white;
            text-decoration: none;
            border-radius: 8px;
            font-weight: bold;
        }

        a.service-link:hover {
            background: #1d4ed8;
        }

        .controls {
            background: white;
            padding: 22px;
            border-radius: 14px;
            box-shadow: 0 4px 16px rgba(0, 0, 0, 0.05);
        }

        button {
            border: none;
            border-radius: 8px;
            padding: 12px 18px;
            margin: 5px 8px 5px 0;
            color: white;
            font-weight: bold;
            cursor: pointer;
        }

        .danger {
            background: #dc2626;
        }

        .success {
            background: #16a34a;
        }

        .message {
            margin-top: 15px;
            color: #475569;
        }

        footer {
            text-align: center;
            padding: 25px;
            color: #64748b;
        }
    </style>
</head>

<body>
    <header>
        <h1>Smart Incident Monitor</h1>
        <p>Monitoring, incident detection and automatic application recovery</p>
    </header>

    <main>
        <section class="status-panel">
            <div>
                <h2>Application Health</h2>
                <div id="health-status" class="status-text">
                    Checking application status...
                </div>
            </div>

            <div>
                <strong>Project:</strong> Smart Incident Monitoring & Auto-Healing
            </div>
        </section>

        <h2 class="section-title">Monitoring Services</h2>

        <section class="services">
            <div class="service-card">
                <h3>Application</h3>
                <p>Main Flask application and health monitoring APIs.</p>
                <a class="service-link" href="/" target="_blank">Open App</a>
            </div>

            <div class="service-card">
                <h3>Prometheus</h3>
                <p>Collects application metrics and evaluates alert rules.</p>
                <a class="service-link" href="http://localhost:9090" target="_blank">
                    Open Prometheus
                </a>
            </div>

            <div class="service-card">
                <h3>Grafana</h3>
                <p>Visualizes application health and monitoring metrics.</p>
                <a class="service-link" href="http://localhost:3000" target="_blank">
                    Open Grafana
                </a>
            </div>

            <div class="service-card">
                <h3>Alertmanager</h3>
                <p>Receives Prometheus alerts and forwards incidents.</p>
                <a class="service-link" href="http://localhost:9093" target="_blank">
                    Open Alertmanager
                </a>
            </div>

            <div class="service-card">
                <h3>Auto-Healer</h3>
                <p>Receives alerts and attempts automatic recovery.</p>
                <a class="service-link" href="http://localhost:8080/health" target="_blank">
                    Check Healer
                </a>
            </div>
        </section>

        <h2 class="section-title">Incident Simulation</h2>

        <section class="controls">
            <p>
                Simulate an application failure and observe how Prometheus,
                Alertmanager and the Auto-Healer respond.
            </p>

            <button class="danger" onclick="simulateFailure()">
                Simulate Failure
            </button>

            <button class="success" onclick="recoverApplication()">
                Recover Application
            </button>

            <div id="action-message" class="message"></div>
        </section>
    </main>

    <footer>
        Smart Incident Monitor | Monitoring and Auto-Healing Platform
    </footer>

    <script>
        async function updateHealth() {
            const statusElement = document.getElementById("health-status");

            try {
                const response = await fetch("/health");

                if (response.ok) {
                    statusElement.textContent = "● Healthy";
                    statusElement.style.color = "#16a34a";
                } else {
                    statusElement.textContent = "● Unhealthy";
                    statusElement.style.color = "#dc2626";
                }
            } catch (error) {
                statusElement.textContent = "● Application unavailable";
                statusElement.style.color = "#dc2626";
            }
        }

        async function simulateFailure() {
            const response = await fetch("/failure/on");
            const result = await response.json();

            document.getElementById("action-message").textContent =
                result.message + ". Prometheus will detect the failure.";

            updateHealth();
        }

        async function recoverApplication() {
            const response = await fetch("/failure/off");
            const result = await response.json();

            document.getElementById("action-message").textContent =
                result.message;

            updateHealth();
        }

        updateHealth();
        setInterval(updateHealth, 5000);
    </script>
</body>
</html>
    """)


# Health check API
@app.route("/health")
def health():
    if app_healthy:
        return jsonify({"status": "healthy"}), 200

    return jsonify({"status": "unhealthy"}), 503


# Simulate application failure
@app.route("/failure/on")
def simulate_failure():
    global app_healthy

    app_healthy = False
    APP_HEALTH.set(0)

    return jsonify({
        "message": "Failure simulated",
        "status": "unhealthy"
    }), 200


# Recover the application
@app.route("/failure/off")
def recover_application():
    global app_healthy

    app_healthy = True
    APP_HEALTH.set(1)

    return jsonify({
        "message": "Application recovered",
        "status": "healthy"
    }), 200


# Prometheus metrics endpoint
@app.route("/metrics")
def metrics():
    return Response(
        generate_latest(),
        mimetype=CONTENT_TYPE_LATEST
    )


# Start Flask application
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
