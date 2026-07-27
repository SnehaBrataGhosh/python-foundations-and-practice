# Install and use requests to fetch data from https://api.github.com.
import requests  # External library for HTTP requests

# Send GET request to GitHub API
response = requests.get("https://api.github.com")  
# 'response' holds the HTTP response object.

print("Status Code:", response.status_code)  
# Prints the HTTP status code (200 = success)

print("Content:", response.json())  
# Converts response to JSON (dictionary form) and prints it.

"""
📖 Paragraph Explanation:
1. requests is used to send HTTP requests.
2. .get("url") fetches data from a website.
3. response.status_code tells if request was successful.
4. response.json() parses data into Python dictionary.
5. Key learning: requests makes API calls simple.
"""
