import os
import json

from collections import Counter
from urllib.request import Request, urlopen
from urllib.parse import urlencode

# ============================================================
# FRIEBROWNIE // BLUE OCEAN
# GitHub API Integration
# ============================================================

USERNAME = "friebrownie"
API_URL = "https://api.github.com"

TOKEN = os.getenv("PROFILE_REST_TOKEN")

HEADERS = {
    "Accept": "application/vnd.github+json",
    "User-Agent": "Friebrownie-Profile"
}

if TOKEN:
    HEADERS["Authorization"] = f"Bearer {TOKEN}"


# ------------------------------------------------------------
# API REQUEST
# ------------------------------------------------------------

def github_request(endpoint):

    request = Request(
        f"{API_URL}{endpoint}",
        headers=HEADERS
    )

    with urlopen(request, timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))


# ------------------------------------------------------------
# USER INFORMATION
# ------------------------------------------------------------

def get_user():

    return github_request(f"/users/{USERNAME}")


# ------------------------------------------------------------
# PUBLIC REPOSITORIES
# ------------------------------------------------------------

def get_repositories():

    repositories = []
    page = 1

    while True:

        result = github_request(
            f"/users/{USERNAME}/repos"
            f"?per_page=100&page={page}"
        )

        repositories.extend(result)

        if len(result) < 100:
            break

        page += 1

    return [
        repo for repo in repositories
        if not repo["private"]
    ]


# ------------------------------------------------------------
# GITHUB STATISTICS
# ------------------------------------------------------------

def get_stats(repositories):

    return {
        "repositories": len(repositories),

        "stars": sum(
            repo["stargazers_count"]
            for repo in repositories
        ),

        "forks": sum(
            repo["forks_count"]
            for repo in repositories
        ),

        "followers": get_user()["followers"]
    }


# ------------------------------------------------------------
# PROGRAMMING LANGUAGES
# ------------------------------------------------------------

def get_languages(repositories):

    languages = Counter()

    for repo in repositories:

        if repo["fork"] or repo["name"] == USERNAME:
            continue

        data = github_request(
            f"/repos/{USERNAME}/{repo['name']}/languages"
        )

        languages.update(data)

    total = sum(languages.values())

    if total == 0:
        return []

    return [
        {
            "name": language,
            "bytes": amount,
            "percentage": round(amount / total * 100, 2)
        }

        for language, amount in languages.most_common()
    ]


# ------------------------------------------------------------
# RECENT PUBLIC PUSH EVENTS
# ------------------------------------------------------------

def get_recent_activity(limit=6):

    events = github_request(
        f"/users/{USERNAME}/events/public?per_page=100"
    )

    activity = []

    for event in events:

        if event["type"] != "PushEvent":
            continue

        if event["repo"]["name"].lower() == f"{USERNAME}/{USERNAME}".lower():
            continue

        payload = event.get("payload", {})

        activity.append({
            "repository": event["repo"]["name"],
            "branch": payload.get("ref", "").removeprefix(
                "refs/heads/"
            ),
            "sha": payload.get("head", "")[:7],
            "date": event["created_at"]
        })

        if len(activity) >= limit:
            break

    return activity


# ------------------------------------------------------------
# SEARCH PUBLIC ISSUES AND PULL REQUESTS
# ------------------------------------------------------------

def get_search_count(query):

    parameters = urlencode({
        "q": query,
        "per_page": 1
    })

    result = github_request(
        f"/search/issues?{parameters}"
    )

    return result["total_count"]


# ------------------------------------------------------------
# COMPLETE PROFILE DATA
# ------------------------------------------------------------

def get_profile_data():

    repositories = get_repositories()
    stats = get_stats(repositories)

    stats["pull_requests"] = get_search_count(
        f"author:{USERNAME} is:pr is:public"
    )

    stats["issues"] = get_search_count(
        f"author:{USERNAME} is:issue is:public"
    )

    return {
        "username": USERNAME,
        "stats": stats,
        "languages": get_languages(repositories),
        "activity": get_recent_activity()
    }


# ------------------------------------------------------------
# CONNECTION TEST
# ------------------------------------------------------------

if __name__ == "__main__":

    print("=" * 55)
    print("FRIEBROWNIE // GITHUB API")
    print("=" * 55)

    data = get_profile_data()

    print(
        json.dumps(
            data,
            indent=4,
            ensure_ascii=False
        )
    )

    print("=" * 55)
    print("[OK] GitHub API connected successfully.")