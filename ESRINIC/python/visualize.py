import geopandas as gpd
import matplotlib.pyplot as plt

# Load the GeoJSON file you saved
gdf = gpd.read_file("ESRINIC/resources/Admin_Boundary_State.geojson")
gdf2 = gpd.read_file("ESRINIC/resources/Admin_Boundary_Country.geojson")
gdf3 = gpd.read_file("ESRINIC/resources/Admin_Boundary_District.geojson")

# Print basic info
print(gdf.head())
print(gdf.crs)
print(gdf.columns)  # Print all columns

# Plot
ax = gdf.plot(edgecolor="black", facecolor="lightblue", figsize=(10, 8))
ax2 = gdf3.plot(ax=ax, edgecolor="green", facecolor="none")  # Overlay district boundaries
gdf2.plot(ax=ax2, edgecolor="red", facecolor="none")  # Overlay country boundaries
ax.set_aspect('equal')  # Ensure correct aspect ratio
plt.title("Administrative Boundaries of India and Country")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
# Annotate each state with its population
# for idx, row in gdf.iterrows():
#     centroid = row['geometry'].centroid
#     pop = row.get('school_gis.sde.StatePopulation.tot_p', None)
#     if pop is not None:
#         plt.annotate(f"{pop}", xy=(centroid.x, centroid.y), fontsize=8, ha='center', color='red')
plt.show()
