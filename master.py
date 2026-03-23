import requests
import time

API_KEY = "AIzaSyDt_IUXezD1SLMFH8eh9fsfQMFruMBoNWs"
CX = "[95626976302-3l4siucdjctvjpemsufn0ua9id3n7ofe.apps.googleusercontent.com](http://95626976302-3l4siucdjctvjpemsufn0ua9id3n7ofe.apps.googleusercontent.com/)"

def google_search(query, api_key, cx, num_results=10):
    url = "https://www.googleapis.com/customsearch/v1"
    
    params = {
        "q": query,
        "key": api_key,
        "cx": cx,
        "num": num_results
    }

    response = requests.get(url, params=params)
    
    if response.status_code != 200:
        print("Error:", response.status_code, response.text)
        return []

    data = response.json()
    results = []

    for item in data.get("items", []):
        results.append({
            "title": item.get("title"),
            "link": item.get("link"),
            "snippet": item.get("snippet")
        })

    return results


def run_queries(queries):
    all_results = []

    for q in queries:
        print(f"\n🔎 Searching: {q}")
        results = google_search(q, API_KEY, CX)

        for r in results:
            print(f"\nTitle: {r['title']}")
            print(f"Link: {r['link']}")
            print(f"Snippet: {r['snippet']}")

        all_results.extend(results)

        # Avoid hitting rate limits
        time.sleep(1)

    return all_results


if __name__ == "__main__":
    queries = [
        'site:linkedin.com "solar sales" "Denver"',
        'intitle:"solar company" "Colorado" contact',
        '"roofing company" "Colorado" email',
        'site:instagram.com "real estate agent" Denver'
    ]

    run_queries(queries)
