# Import pipeline
from transformers import pipeline

# Load the sentiment analysis pipeline
print("Loading BERT Model...")
classifier = pipeline("sentiment-analysis")

print("Model Loaded Successfully!")

# Get user input
review = input("Enter a Movie Review: ")

# Predict sentiment
result = classifier(review)

# Display result
print("\nPrediction")
print("----------------------")
print("Review :", review)
print("Sentiment :", result[0]['label'])
print("Confidence :", round(result[0]['score']*100,2),"%")
