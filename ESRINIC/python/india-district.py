import requests, json

url = "https://geoportal.nic.in/nicgis/rest/services/ESRINIC/Admin_Boundary/MapServer/2/query"
params = {
    "where": "1=1",
    "outFields": "*",
    "returnGeometry": "true",
    "f": "geojson",
    "resultRecordCount": 1000
}
r = requests.get(url, params=params, timeout=60)
r.raise_for_status()
with open("ESRINIC/resources/Admin_Boundary_District.geojson", "w", encoding="utf-8") as f:
    f.write(r.text)
print("Wrote Admin_Boundary_Country.geojson")
