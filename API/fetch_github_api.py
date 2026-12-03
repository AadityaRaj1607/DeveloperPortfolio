import json
import urllib.request

GITHUB_USERNAME = "AadityaRaj1607"
URL = f"https://api.github.com/users/{GITHUB_USERNAME}"

def fetch_profile():
    req = urllib.request.Request(
        URL,
        headers={"User-Agent": "DeveloperPortfolio-Capstone"}
    )
    with urllib.request.urlopen(req) as response:
        status = response.status
        data = json.loads(response.read().decode("utf-8"))

    extracted = {
        "status_code": status,
        "username": data.get("login"),
        "name": data.get("name"),
        "public_repos": data.get("public_repos"),
        "followers": data.get("followers"),
        "profile_url": data.get("html_url"),
        "created_at": data.get("created_at")
    }

    with open("api_response.json", "w", encoding="utf-8") as f:
        json.dump(extracted, f, indent=4)

    print(f"Success (HTTP {status})! Saved API output to api_response.json")
    print(json.dumps(extracted, indent=2))

if __name__ == "__main__":
    fetch_profile()
