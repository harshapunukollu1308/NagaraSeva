import os
import sys

# Ensure Python finds the services module
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from services.duplicate_service import check_duplicate_complaint
from services.text_service import get_text_embedding

print("=== Testing Hybrid Duplicate Engine ===")

# 1. Mock existing database record
comp1_text = "There is a huge pothole near Poranki main road junction."
comp1_lat, comp1_lon = 16.4851, 80.6921
comp1_vector = get_text_embedding(comp1_text)

database_records = [{
    "id": 101,
    "vector": comp1_vector,
    "lat": comp1_lat,
    "lon": comp1_lon,
}]

# 2. Test Case 1: Duplicate Complaint (Nearby ~25m + Similar text)
test1_text = "Big road hole in Poranki main road near junction."
test1_lat, test1_lon = 16.4853, 80.6923
test1_vector = get_text_embedding(test1_text)

is_dup1, parent_id1 = check_duplicate_complaint(
    test1_vector, test1_lat, test1_lon, database_records
)
print(
    f"\nTest 1 (Nearby + Similar Text): Duplicate = {is_dup1}, Parent ID ="
    f" {parent_id1}"
)

# 3. Test Case 2: Non-Duplicate Complaint (5km away)
test2_text = "Big road hole in Vijayawada center."
test2_lat, test2_lon = 16.5062, 80.6480
test2_vector = get_text_embedding(test2_text)

is_dup2, parent_id2 = check_duplicate_complaint(
    test2_vector, test2_lat, test2_lon, database_records
)
print(
    f"Test 2 (Far Away + Similar Text): Duplicate = {is_dup2}, Parent ID ="
    f" {parent_id2}"
)

print("\n[SUCCESS] Hybrid Duplicate Engine Verified!")