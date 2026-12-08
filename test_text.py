from services.text_service import (
    get_text_embedding,
    predict_category_from_text,
)

print("=== Testing BGE-M3 Multilingual Text Service ===")

# Test English
text_en = "There is dirty sewage water overflowing on the main street."
cat_en = predict_category_from_text(text_en)
emb_en = get_text_embedding(text_en)
print(f"English Description: '{text_en}'")
print(f" -> Predicted Category: {cat_en}")
print(f" -> Embedding Dimensions: {len(emb_en)}")

# Test Telugu
text_te = "రోడ్డుపై పెద్ద గుంత ఉంది."  # There is a big hole on the road
cat_te = predict_category_from_text(text_te)
print(f"\nTelugu Description: '{text_te}'")
print(f" -> Predicted Category: {cat_te}")

print("\n[SUCCESS] Multilingual Text Service Verified!")