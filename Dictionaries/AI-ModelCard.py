model_card = {
    "model_name":  "StudentAI",
    "version":     "1.0",
    "accuracy":    0.87,
    "trained_on":  50000,
    "tasks":       ["classification", "prediction", "detection"],
    "created_by":  "Ali Hassan"
}
print("Model:", model_card["model_name"])
print("Accuracy:", model_card["accuracy"])

model_card["language"] = "Python"

model_card["accuracy"] = 0.93
print("Updated Accuracy:", model_card["accuracy"])

print("All keys:", list(model_card.keys()))