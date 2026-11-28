from flask import Flask, render_template
from services.api_client import APIClient

app = Flask(__name__)
api_client = APIClient()


@app.route("/")
def index():
    ipv4 = api_client.get_ipv4()
    ipv6 = api_client.get_ipv6()
    ip_for_location = ipv4 or ipv6
    location = api_client.get_geolocation(ip_for_location) if ip_for_location else {}
    location = location or {}

    return render_template(
        "index.html",
        ipv4=ipv4 or "Not available",
        ipv6=ipv6 or "Not available",
        city=location.get("city") or "Not available",
        country=location.get("country") or "Not available",
        isp=location.get("isp") or "Not available",
    )


if __name__ == "__main__":
    app.run(debug=True)
