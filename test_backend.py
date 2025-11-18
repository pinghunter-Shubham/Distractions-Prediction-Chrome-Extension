import requests
import json

BACKEND_URL = "http://127.0.0.1:8000/classify"

test_cases = [
    {"url": "https://github.com", "title": "GitHub - Where the world builds software"},
    {"url": "https://reddit.com", "title": "Reddit - The front page of the internet"},
    {"url": "https://arxiv.org", "title": "arXiv - Cornell University"},
]

print("Testing Predictive Tab Manager Backend\n" + "="*50)

for test in test_cases:
    try:
        response = requests.post(BACKEND_URL, json=test)
        result = response.json()
        print(f"\nURL: {test['url']}")
        print(f"Context: {result['context']}")
        print(f"Confidence: {result['confidence']*100:.0f}%")
        print(f"Message: {result['message']}")
    except Exception as e:
        print(f"Error testing {test['url']}: {e}")

print("\n" + "="*50)
print("All tests completed!")
