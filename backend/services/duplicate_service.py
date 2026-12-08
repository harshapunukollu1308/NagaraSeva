import math
import numpy as np


def haversine_distance(
    lat1: float, lon1: float, lat2: float, lon2: float
) -> float:
  """Calculates distance between two GPS points in meters."""
  R = 6371000  # Earth radius in meters
  phi1, phi2 = math.radians(lat1), math.radians(lat2)
  dphi = math.radians(lat2 - lat1)
  dlambda = math.radians(lon2 - lon1)

  a = (
      math.sin(dphi / 2) ** 2
      + math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2) ** 2
  )
  return R * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))


def check_duplicate_complaint(
    new_text_vector: list,
    new_lat: float,
    new_lon: float,
    existing_complaints: list,
) -> tuple:
  """Compares a new complaint against existing database records.

  existing_complaints format: list of dicts [{'id': 1, 'vector': [...], 'lat':
  16.5, 'lon': 80.6}]
  """
  if not new_text_vector or new_lat is None or new_lon is None:
    return False, None

  vec_a = np.array(new_text_vector)

  for comp in existing_complaints:
    # 1. Spatial Check (Within 100 meters)
    dist = haversine_distance(new_lat, new_lon, comp["lat"], comp["lon"])
    if dist <= 100.0:
      # 2. Text Similarity Check
      vec_b = np.array(comp["vector"])
      cosine_sim = float(
          np.dot(vec_a, vec_b) / (np.linalg.norm(vec_a) * np.linalg.norm(vec_b))
      )

      # Flag duplicate if distance <= 100m AND similarity >= 0.75
      if cosine_sim >= 0.75:
        return True, comp["id"]

  return False, None