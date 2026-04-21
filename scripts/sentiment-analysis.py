#!/usr/bin/env python3
"""Azure Text Analytics - Sentiment Analysis Demo
Author: José Carol Lemus Reyes | Cert: AI-900"""
import os, json

def demo_sentiment():
    samples = [
        {"text": "The hotel was fantastic!", "sentiment": "positive", "score": 0.987},
        {"text": "Terrible experience.", "sentiment": "negative", "score": 0.956},
        {"text": "Product works as described.", "sentiment": "neutral", "score": 0.834},
    ]
    print("AZURE SENTIMENT ANALYSIS DEMO")
    for s in samples:
        emoji = {"positive":"😊","negative":"😠","neutral":"😐"}[s["sentiment"]]
        print(f"  {emoji} [{s['sentiment'].upper()}] ({s['score']}) \"{s['text']}\"")

if __name__ == "__main__":
    demo_sentiment()
