from transformers import pipeline

#load per_trained DiatilBERT sentiment  pipeline
classifier = pipeline("sentiment-analysis")

results = classifier(["This course is absolutely amazing!"])
print (results) 

 # Output: [{'label': 'POSITIVE', 'score': 0.9998}]

# Summarization pipeline
summarizer = pipeline("summarization")
summary = summarizer("long new article text ....")
print(summary)