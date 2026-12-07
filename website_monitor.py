
import urllib.request
import urllib.error
from datetime import datetime

# Websites to monitor
websites = [
    "https://example.com",
    "https://www.google.com",
    "https://invalid-example-123.com"
]

# Function to check website availability
def check_website(url):

    print(f"\nChecking {url}")

    try:
        request = urllib.request.Request(
            url,
            headers={"User-Agent": "PythonWebsiteMonitor/1.0"}
        )

        with urllib.request.urlopen(request, timeout=10) as response:
            status_code = response.status

            print("Status:", status_code)
            print("Result: Website is working")

            return status_code, "Website is working"

    except urllib.error.HTTPError as error:
        print("Status:", error.code)
        print("Result: Website responded with an HTTP error")

        return error.code, "HTTP error"

    except (urllib.error.URLError, TimeoutError, OSError) as error:
        print("Result: Website is unavailable")
        print("Error:", error)

        return "N/A", "Website is unavailable"


# Main monitoring program
with open("monitor.log", "a", encoding="utf-8") as log_file:

    for website in websites:

        status, result = check_website(website)

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        log_file.write(
            f"{timestamp} | {website} | Status: {status} | {result}\n"
        )

print("\nMonitoring completed!")
print("Results saved in monitor.log")
